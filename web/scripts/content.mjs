// Turns the lessons of the repository into the data of the website.
//
//   npm run content
//
// It reads what `uv run nemwer build` wrote (docs/app-data.md describes that) and writes small files that a page
// can load one by one: public/data and public/models. Git ignores both. Another folder can be given in NEMWER_BUILD.

import { copyFileSync, existsSync, mkdirSync, readFileSync, rmSync, writeFileSync } from 'node:fs';
import { dirname, join, resolve } from 'node:path';
import { fileURLToPath } from 'node:url';

const LEVELS = ['foundations', 'core', 'advanced', 'expert'];
const isReady = (card) => card.state === 'ready';
const sunsOf = (unit) => (unit.checkpoint ? [...unit.lessons, unit.checkpoint] : unit.lessons);

/** Keeps what was worked out once for the whole index, because it is needed for each of many hundred chapters. */
const remember = (make) => {
  const made = new WeakMap();
  return (index) => made.get(index) ?? made.set(index, make(index)).get(index);
};

/** Every lesson with the place where it stands. Checkpoints teach nothing new, so they are left out. */
const places = remember((index) => index.subjects.flatMap((subject) => subject.units.flatMap((unit) => unit.lessons.map((lesson) => ({ lesson, unit: unit.id, subject: subject.id })))));

/** Which lesson teaches a concept. A lesson that can be opened wins over one that is still being written. */
const teachers = remember((index) => {
  const found = new Map();
  for (const place of places(index)) {
    for (const concept of place.lesson.teaches) {
      if (!found.has(concept) || (isReady(place.lesson) && !isReady(found.get(concept).lesson))) found.set(concept, place);
    }
  }
  return found;
});

/** Which lessons need a concept. */
const learners = remember((index) => {
  const found = new Map();
  for (const place of places(index)) for (const concept of place.lesson.needs) found.set(concept, [...(found.get(concept) ?? []), place]);
  return found;
});

const once = (items, key) => [...new Map(items.map((item) => [key(item), item])).values()];
const wayTo = ({ lesson, unit }) => ({ title: lesson.title, lesson: lesson.id, unit, ready: isReady(lesson) });

/** What somebody should know first. That is what a lesson builds on, or what a checkpoint asks about, as far as it can be learned here. */
function firstFor(index, lesson, isCheckpoint) {
  const taught = teachers(index);
  const wanted = isCheckpoint ? [...new Set([...lesson.needs, ...lesson.teaches])] : lesson.needs;
  return wanted.filter((concept) => taught.has(concept) && isReady(taught.get(concept).lesson) && taught.get(concept).lesson.id !== lesson.id);
}

/** A lesson in a list, with everything that says whether somebody can start it. */
function card(index, lesson, isCheckpoint = false) {
  const { id, title, level, state, minutes } = lesson;
  return { id, title, level, state, ...(minutes ? { minutes } : {}), after: firstFor(index, lesson, isCheckpoint) };
}

// the first words of animals that keep their capital
const PLACES = new Set(
  `African Aldabra American Andean Antarctic Arctic Argentine Asian Atlantic Australian Baikal Brazilian California Californian Canada Canadian Caribbean Chinese
  Cuban Dalmatian Egyptian Etruscan Eurasian European Florida Galápagos Gila Greenland Hawaiian Himalayan Humboldt Indian Indonesian Italian Japanese Jonah Komodo
  Labrador Magadi Malayan Mariana Mediterranean Mexican Mnevis Mongolian Moorish New Norwegian Pacific Persian Philippine Pompeii Roman Saharan Siberian Somali
  Sumatran Syrian Tasmanian Tibetan Weddell`.split(/\s+/),
);

/** An animal in the middle of a sentence: "the cat", but "the European eel" and "the Cuvier’s beaked whale". */
export function called(name) {
  const [first] = name.split(' ');
  return `the ${PLACES.has(first) || /[’']/.test(first) ? name : name.charAt(0).toLowerCase() + name.slice(1)}`;
}

/** Most of its lessons have this level. Of two that are equally frequent, it is the lower one. */
function levelOf(unit) {
  const often = (level) => unit.lessons.filter((lesson) => lesson.level === level).length;
  return LEVELS.reduce((best, level) => (often(level) > often(best) ? level : best));
}

const chapterCard = (index, unit) => ({
  id: unit.id,
  title: unit.title,
  level: levelOf(unit),
  animal: { model: unit.animal.model, name: unit.animal.name, called: called(unit.animal.name) },
  lessons: unit.lessons.map((lesson) => card(index, lesson)),
  ...(unit.checkpoint ? { checkpoint: card(index, unit.checkpoint, true) } : {}),
});

export function shelf(index) {
  // a good first lesson builds on nothing that another lesson here teaches
  const first = (subjects) => {
    const ready = subjects.flatMap((subject) =>
      subject.units.flatMap((unit) => unit.lessons.filter(isReady).map((lesson) => ({ lesson: card(index, lesson), subject: subject.id, unit: unit.id }))),
    );
    return ready.find(({ lesson }) => !lesson.after.length) ?? ready[0] ?? null;
  };
  return {
    subjects: index.subjects.map((subject) => {
      const { id, title, area, line, units } = subject;
      const lessons = units.flatMap(sunsOf);
      return { id, title, area, line, units: units.length, lessons: lessons.length, ready: lessons.filter(isReady).length, first: first([subject]) };
    }),
    start: first(index.subjects),
  };
}

/** A subject as a list of its chapters. It stays small, because every page of somebody who learns it loads it. */
export function subjectFile(index, id) {
  const { title, area, line, units } = index.subjects.find((subject) => subject.id === id);
  return { id, title, area, line, units: units.map((unit) => chapterCard(index, unit)) };
}

const MOST_NEXT = 4;

/** Everything about one chapter, for its page. */
export function chapterFile(index, subject, id) {
  const unit = index.subjects.find((one) => one.id === subject).units.find((one) => one.id === id);
  const taught = teachers(index);
  const near = (place) => (place.subject !== subject ? 0 : place.unit === id ? 2 : 1);

  const details = (lesson) => {
    const needs = lesson.needs.filter((concept) => !lesson.teaches.includes(concept));
    const builds_on = needs.flatMap((concept) => {
      const place = taught.get(concept);
      if (place) return place.lesson.id === lesson.id ? [] : [wayTo(place)];
      return index.concepts[concept] ? [{ title: index.concepts[concept].title }] : [];
    });
    const next = lesson.teaches.flatMap((concept) => learners(index).get(concept) ?? []).filter((place) => place.lesson.id !== lesson.id);
    const leads_to = once(next, (place) => place.lesson.id)
      .sort((a, b) => near(b) - near(a))
      .slice(0, MOST_NEXT)
      .map(wayTo);
    return { ...lesson, after: firstFor(index, lesson, false), builds_on: once(builds_on, (way) => way.lesson ?? way.title), leads_to };
  };

  return {
    ...unit,
    subject,
    level: levelOf(unit),
    animal: { ...unit.animal, called: called(unit.animal.name) },
    lessons: unit.lessons.map(details),
    ...(unit.checkpoint ? { checkpoint: { ...unit.checkpoint, after: firstFor(index, unit.checkpoint, true), builds_on: [], leads_to: [] } } : {}),
  };
}

/** A lesson with its place on the map and the ideas that it teaches, so that its page needs no other file. */
export function placeLesson(index, lesson) {
  const subject = index.subjects.find((one) => one.id === lesson.id.split('/')[0]);
  const unit = subject.units.find((one) => one.id === lesson.unit);
  return {
    ...lesson,
    subject: { id: subject.id, title: subject.title },
    chapter: chapterCard(index, unit),
    ideas: lesson.teaches.flatMap((id) => (index.concepts[id] ? [{ id, title: index.concepts[id].title, summary: index.concepts[id].summary }] : [])),
  };
}

export function searchEntries(index) {
  const taught = teachers(index);
  const entries = [];
  for (const subject of index.subjects) {
    entries.push({ kind: 'subject', id: subject.id, title: subject.title, subject: subject.id, words: subject.line, ready: subject.units.length > 0 });
    for (const unit of subject.units) {
      entries.push({ kind: 'chapter', id: `${subject.id}/${unit.id}`, title: unit.title, subject: subject.id, words: `${unit.question} ${unit.summary}`, ready: true });
      for (const lesson of sunsOf(unit)) {
        entries.push({ kind: 'lesson', id: lesson.id, title: lesson.title, subject: subject.id, within: unit.id, level: lesson.level, words: lesson.goal, ready: isReady(lesson) });
      }
    }
  }
  for (const [id, concept] of Object.entries(index.concepts)) {
    const others = concept.aliases.map((alias) => alias.split('/').at(-1).replaceAll('-', ' '));
    const lesson = taught.get(id)?.lesson;
    entries.push({ kind: 'idea', id, title: concept.title, subject: id.split('/')[0], within: lesson?.id, level: concept.level, words: [concept.summary, ...others].join(' '), ready: lesson !== undefined && isReady(lesson) });
  }
  return entries;
}

/**
 * A drawing that can stand inside a page. Its ids get a prefix, because two drawings on one page may use the same
 * ones, and data-part keeps the name of each part. Drawings are only lines and shapes, so anything else is refused.
 */
export function drawing(svg, name) {
  const plain = svg.replace(/<\?xml.*?\?>/s, '').replace(/<!--.*?-->/gs, '').replace(/<title>.*?<\/title>/s, '').trim();
  if (/<(script|foreignObject|iframe|image|a|animate|set)\b/i.test(plain) || /\son\w+\s*=/i.test(plain) || /href\s*=\s*["'](?!#)/i.test(plain) || /url\(\s*["']?(?!#)/i.test(plain)) {
    throw new Error(`The drawing ${name} holds more than lines and shapes.`);
  }
  return plain
    .replace(/\sid="([^"]+)"/g, (_, id) => ` id="${name}-${id}" data-part="${id}"`)
    .replace(/url\(#([^)]+)\)/g, (_, id) => `url(#${name}-${id})`)
    .replace(/href="#([^"]+)"/g, (_, id) => `href="#${name}-${id}"`);
}

const AS_THEY_ARE = new Set(['tex', 'mathml', 'svg', 'file', 'poster', 'alive', 'alive_turn', 'doi', 'link', 'id', 'quote', 'credit_line', 'credit_lines']);
const PIECES = new Set(['text', 'strong', 'emphasis', 'maths', 'cite', 'term', 'gap']);

/** Real quotes and apostrophes instead of the straight ones that the files are written with. `before` is the sign in front of the text. */
const quotes = (text, before = '') =>
  text.replace(/["']/g, (sign, at) => {
    const opens = /^$|[\s([{“‘/–—-]/.test(at ? text[at - 1] : before);
    return sign === '"' ? (opens ? '“' : '”') : opens ? '‘' : '’';
  });

export function typeset(value, key = '') {
  if (AS_THEY_ARE.has(key) || value === null || value === undefined) return value;
  if (typeof value === 'string') return quotes(value);
  if (Array.isArray(value)) {
    if (!value.some((item) => PIECES.has(item?.type))) return value.map((item) => typeset(item, key));
    let before = '';
    const set = (piece) => {
      if (Array.isArray(piece.content)) return { ...piece, content: piece.content.map(set) };
      if (typeof piece.text !== 'string') {
        if (piece.type !== 'cite') before = '…';
        return typeset(piece);
      }
      const text = quotes(piece.text, before).replace(/(\d)-(?=\d)/g, '$1\u2060-\u2060'); // 50-50 stays on one line
      before = piece.text.at(-1) ?? before;
      return { ...piece, text };
    };
    return value.map(set);
  }
  if (typeof value === 'object') return Object.fromEntries(Object.entries(value).map(([name, item]) => [name, typeset(item, name)]));
  return value;
}

/** A lesson with its drawings inside, and the names of all other files it needs. */
export function prepareLesson(lesson, read) {
  const files = new Set();
  const visit = (value) => {
    if (Array.isArray(value)) return value.map(visit);
    if (typeof value !== 'object' || value === null) return value;
    const made = Object.fromEntries(Object.entries(value).map(([key, item]) => [key, visit(item)]));
    if (typeof made.file === 'string') {
      if (made.file.endsWith('.svg')) {
        const { file, ...rest } = made;
        return { ...rest, svg: drawing(read(file), file.split('/').at(-1).replace('.svg', '')) };
      }
      for (const key of ['file', 'poster', 'alive', 'alive_turn']) {
        if (typeof made[key] !== 'string') continue;
        files.add(made[key]);
        made[key] = made[key].startsWith('models/') ? `/${made[key]}` : `/data/${made[key]}`;
      }
    }
    return made;
  };
  return { lesson: visit(lesson), files: [...files] };
}

export function works(lessons) {
  const found = new Map();
  for (const lesson of lessons) {
    const subject = lesson.id.split('/')[0];
    for (const { number: _, evidence: __, adapted: ___, ...work } of lesson.sources) {
      const key = `${subject} ${work.id}`;
      if (!found.has(key)) found.set(key, { ...work, subject, lessons: [] });
      found.get(key).lessons.push({ id: lesson.id, title: lesson.title });
    }
  }
  return [...found.values()];
}

const ICONS = ['favicon/favicon.ico', 'favicon/favicon.svg', ...['apple-touch-icon', 'app-icon-192', 'app-icon-512', 'app-icon-maskable-512'].map((name) => `app-icon/${name}.png`)];

function run() {
  const web = resolve(dirname(fileURLToPath(import.meta.url)), '..');
  const from = resolve(process.env.NEMWER_BUILD ?? join(web, '..', 'build', 'app'));
  if (!existsSync(join(from, 'index.json'))) {
    console.error(`There are no lessons in ${from} yet. In the main folder of the repository, run:\n\n  uv run nemwer build\n`);
    process.exit(1);
  }
  const out = join(web, 'public');
  const read = (name) => readFileSync(join(from, name), 'utf8');
  const write = (name, value) => {
    mkdirSync(dirname(join(out, name)), { recursive: true });
    writeFileSync(join(out, name), JSON.stringify(value));
  };
  const copy = (name, to) => {
    mkdirSync(dirname(join(out, to)), { recursive: true });
    copyFileSync(join(from, name), join(out, to));
  };
  for (const folder of ['data', 'models', 'icons']) rmSync(join(out, folder), { recursive: true, force: true });
  mkdirSync(join(out, 'icons'), { recursive: true });
  for (const name of ICONS) copyFileSync(join(web, '..', 'design', 'logo', name), join(out, 'icons', name.split('/').at(-1)));

  const index = typeset(JSON.parse(read('index.json')));
  const ready = index.subjects.flatMap((subject) => subject.units.flatMap(sunsOf)).filter(isReady);
  const lessons = ready.map(({ id }) => {
    const { lesson, files } = prepareLesson(typeset(JSON.parse(read(`lessons/${id}.json`))), read);
    write(`data/lessons/${id}.json`, placeLesson(index, lesson));
    for (const file of files) copy(file, file.startsWith('models/') ? file : `data/${file}`);
    return lesson;
  });

  write('data/shelf.json', shelf(index));
  write('data/search.json', searchEntries(index));
  write('data/works.json', works(lessons));
  for (const { id, units } of index.subjects) {
    write(`data/subjects/${id}.json`, subjectFile(index, id));
    for (const unit of units) write(`data/chapters/${id}/${unit.id}.json`, chapterFile(index, id, unit.id));
  }
  console.log(`${index.subjects.length} subjects, ${lessons.length} ${lessons.length === 1 ? 'lesson' : 'lessons'}`);
}

if (process.argv[1] === fileURLToPath(import.meta.url)) run();

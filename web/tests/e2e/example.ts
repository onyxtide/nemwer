/**
 * A Nemwer with more in it than the real one has today: a chapter with eight lessons, more chapters, seven more
 * subjects, and people who have learned something already. The tests of the pages use it, and so can you to look at a
 * page:  node tests/e2e/example.ts some/folder  writes all of it there.
 */
import { existsSync, mkdirSync, readdirSync, readFileSync, writeFileSync } from 'node:fs';
import { dirname, join } from 'node:path';
import { fileURLToPath } from 'node:url';
import { chapterFile, placeLesson, prepareLesson, searchEntries, shelf, subjectFile, typeset } from '../../scripts/content.mjs';

const web = join(dirname(fileURLToPath(import.meta.url)), '..', '..');
const read = (name: string) => JSON.parse(readFileSync(join(web, name), 'utf8'));
export const DAY = 86_400_000;
export const CAT = 'quantum-mechanics/the-cat-in-the-box';

const index = typeset(read('../build/app/index.json'));
const qm = index.subjects.find(({ id }: { id: string }) => id === 'quantum-mechanics');
const [first] = qm.units;
index.models.cat.figure = read('public/data/subjects/quantum-mechanics.json').units[0].animal.figure;

const slug = (words: string) => words.toLowerCase().replace(/[^a-z0-9]+/g, '-').replace(/^-|-$/g, '');
const lesson = (subject: string, title: string, after: string[] = [], more: object = {}) => ({
  id: `${subject}/${slug(title)}`,
  title,
  short: title,
  goal: 'Something new.',
  level: 'foundations',
  state: 'ready',
  minutes: 8,
  teaches: [`${subject}/idea-${slug(title)}`],
  needs: after.map((name) => `${subject}/idea-${slug(name)}`),
  ...more,
});
const inQm = (title: string, goal: string, after: string[] = [], more: object = {}) => lesson('quantum-mechanics', title, after, { goal, ...more });

const real = first.lessons[0];
const cat = { ...real, needs: ['quantum-mechanics/idea-powers', 'quantum-mechanics/idea-light-comes-in-packets'] };
first.lessons = [
  inQm('Powers', 'Multiplying a number by itself, and undoing it.', [], { minutes: 6 }),
  inQm('Light comes in packets', 'Light arrives in single packets, and one packet is enough to notice.'),
  inQm('Electrons make waves', 'Things we call particles can bend around corners like waves.'),
  cat,
  inQm('Which slit did it take?', 'Watching a particle changes the pattern it makes.', ['Light comes in packets', 'Electrons make waves']),
  { ...inQm('Measuring twice', 'Check the same thing again and you find the same answer.'), needs: [cat.teaches[0]] },
  { ...inQm('Why big things look ordinary', 'Air and light keep checking everything around us.'), needs: [cat.teaches[0], 'quantum-mechanics/idea-which-slit-did-it-take'] },
  inQm('The limit on knowing', 'Place and speed cannot both be sharp.', ['Which slit did it take?'], { state: 'planned' }),
];
first.checkpoint = { ...first.checkpoint, title: 'Is the box still shut?', state: 'ready', minutes: 10 };

const chapter = (title: string, animal: string, lessons: object[]) => ({
  id: slug(title),
  title,
  question: 'What comes next?',
  summary: '',
  animal: { ...first.animal, model: slug(animal), name: animal },
  lessons,
});
const row = (subject: string, titles: string[], more: object = {}) => titles.map((title, n) => lesson(subject, title, n ? [titles[n - 1]!] : [], more));
const numbered = (title: string, n: number) => Array.from({ length: n }, (_, i) => `${title} ${i + 1}`);
for (const [title, animal, lessons, level] of [
  ['Waves and chances', 'Toad', 7, 'foundations'],
  ['Spin', 'Gazelle', 6, 'foundations'],
  ['Atoms and their colours', 'Tiger', 5, 'foundations'],
  ['Particles that know each other', 'Lion', 6, 'foundations'],
  ['Operators', 'Horseshoe bat', 5, 'core'],
  ['Scattering', 'Gibbon', 5, 'advanced'],
  ['Quantum fields', 'Mantis shrimp', 6, 'expert'],
] as const) {
  qm.units.push(chapter(title, animal, row('quantum-mechanics', numbered(title, lessons), { level })));
}
for (const [subject, title, animal, lessons] of [
  ['mathematics', 'Shapes and change', 'Rabbit', ['Vectors', 'Slopes', 'Powers of ten', 'Angles', 'Areas', 'Limits', 'The derivative', 'The product rule', 'The chain rule', 'Integrals']],
  ['physics', 'How things move', 'Squirrel', ['Newton’s second law', 'Waves in water', 'Energy', 'Pressure']],
  ['cell-biology', 'Inside a cell', 'Potoroo', ['Cell membranes', 'The nucleus', 'Power stations']],
  ['botany', 'How plants live', 'Dodo', ['How leaves catch light', 'Roots']],
  ['chemistry', 'What things are made of', 'Gnat', ['Atoms and elements', 'Bonds', 'Water']],
  ['genetics', 'What is passed on', 'Dachshund', ['What a gene is', 'Copies']],
  ['agriculture', 'Soil and water', 'Mole', ['The water cycle', 'Soil']],
] as const) {
  index.subjects.find(({ id }: { id: string }) => id === subject).units = [chapter(title, animal, row(subject, [...lessons]))];
}
const all: any[] = index.subjects.flatMap(({ units }: any) => units.flatMap(({ lessons }: any) => lessons));
export const idOf = (title: string): string => all.find((one) => one.title === title).id;

// Every made-up lesson has the steps of the cat lesson and three cards of its own.
const say = (text: string, ...more: object[]) => [{ type: 'paragraph', content: [{ type: 'text', text }, ...more] }];
const CARDS: Record<string, [string, string]> = {
  'Electrons make waves': ['Electrons go through two slits, one at a time. What builds up on the screen?', 'Bright and dark stripes, the pattern that waves make.'],
  Vectors: ['An arrow goes 3 to the right and 4 up. How long is it?', '5. Square both, add them and take the root: 9 + 16 = 25.'],
};
const models = join(web, 'public', 'models'); // the build puts them there, with a mark in each name
const folders = Object.fromEntries((existsSync(models) ? readdirSync(models) : []).map((name) => [name.replace(/-[0-9a-f]{8}$/, ''), `models/${name}`]));
const full = prepareLesson(typeset(read(`../build/app/lessons/${CAT}.json`)), (name: string) => readFileSync(join(web, '..', 'build', 'app', name), 'utf8'), folders).lesson;
const written = ({ id, title, teaches }: any) => {
  const [ask, answer] = CARDS[title] ?? [`What do you know about ${title}?`, 'That it is part of this example.'];
  const unit = index.subjects.flatMap(({ units }: any) => units).find(({ lessons }: any) => lessons.some((one: any) => one.id === id)).id;
  const cards = ['a', 'b', 'c'].map((name) => ({ id: name, concept: teaches[0], ask: say(ask), answer: say(answer, { type: 'cite', source: 2, evidence: 'superposition' }) }));
  return placeLesson(index, { ...full, id, title, unit, teaches, cards });
};

/** Every file of the example by its name below data/. */
export const files: Record<string, unknown> = {
  shelf: shelf(index),
  search: searchEntries(index),
  ...Object.fromEntries(index.subjects.map(({ id }: any) => [`subjects/${id}`, subjectFile(index, id)])),
  ...Object.fromEntries(index.subjects.flatMap(({ id, units }: any) => units.map((unit: any) => [`chapters/${id}/${unit.id}`, chapterFile(index, id, unit.id)]))),
  ...Object.fromEntries(all.filter((one) => one !== cat && one.state === 'ready').map((one) => [`lessons/${one.id}`, written(one)])),
  [`lessons/${CAT}`]: placeLesson(index, full),
};

const settings = { name: '', goal: 3, look: 'dark', size: 19, aloud: false, still: false };
const empty = { settings, lessons: {}, concepts: {}, cards: {}, hints: [], mixups: {}, kept: [], days: {} };
const dayName = (at: number) => {
  const day = new Date(at);
  return [day.getFullYear(), day.getMonth() + 1, day.getDate()].map((n) => String(n).padStart(2, '0')).join('-');
};

/** When a test with a learner begins. What the pages say depends on the day, so no test may run into midnight. */
export const EVENING = new Date('2026-12-23T18:30:00').getTime();

/** What somebody knows: for each idea the days until it comes back, 0 for today, and how many cards it has. */
export function learner(known: [title: string, days: number, cards: number][], now = EVENING) {
  const state: any = { ...empty, lessons: {}, concepts: {}, cards: {} };
  known.forEach(([title, days, cards], n) => {
    const at = now - (known.length + 5 - n) * DAY;
    const its = all.find((one) => one.title === title);
    const names = its === cat ? full.cards.slice(0, cards) : ['a', 'b', 'c'].slice(0, cards).map((id) => ({ id, concept: its.teaches[0] }));
    state.lessons[its.id] = { started: at, seen: at, at: 0, steps: {}, done: at, times: 1 };
    for (const concept of its.teaches) state.concepts[concept] = at;
    names.forEach(({ id, concept }: any, k: number) => {
      const due = days ? now + (days + k) * DAY : now - 3_600_000 * (5 - k);
      state.cards[`${its.id}#${id}`] = { due, concept, stability: 3, difficulty: 5, last: now - 3 * DAY, reviews: 2, lapses: 0 };
    });
  });
  return state;
}

/** Alex has learned for three weeks: 15 ideas, three of them sinking, some mistakes and some things to keep. */
export function alex(now = EVENING) {
  const state = learner(
    [['The cat in the box', 0, 3], ['Electrons make waves', 0, 1], ['Vectors', 0, 1], ['Slopes', 1, 2], ['Cell membranes', 1, 1], ['Light comes in packets', 4, 3], ['How leaves catch light', 6, 3], ['Atoms and elements', 5, 3], ['Powers', 16, 3], ['What a gene is', 12, 3], ['Newton’s second law', 14, 3], ['Waves in water', 40, 3], ['The water cycle', 34, 3], ['Powers of ten', 2, 2], ['Angles', 9, 2]],
    now,
  );
  state.settings = { ...settings, name: 'Alex' };
  const at = now - 2 * DAY;
  state.lessons[CAT].steps = { 'square-rule': { tries: 2, right: true, first: false, hints: 1, at }, 'blurred-cat': { tries: 1, right: false, first: false, hints: 0, at }, waiting: { tries: 1, right: true, first: true, hints: 2, at } };
  state.hints = [{ lesson: CAT, step: 'square-rule', hint: 1, at }, { lesson: CAT, step: 'waiting', hint: 1, at }, { lesson: CAT, step: 'waiting', hint: 2, at }];
  const memory = (days: number) => ({ due: now + days * DAY, stability: 3, difficulty: 5, last: now - DAY, reviews: 1, lapses: 0 });
  state.mixups = { 'quantum-mechanics/mixture|quantum-mechanics/superposition': { ideas: ['quantum-mechanics/mixture', 'quantum-mechanics/superposition'], times: 3, at: now } };
  for (let n = 0; n < 22; n++) if (n % 5 !== 3) state.days[dayName(now - n * DAY)] = { ideas: n === 0 ? 2 : n % 4 === 1 ? 1 : 3, reviews: 12, right: 10 + Number(n % 3 === 0), seconds: 1300 + 60 * n };
  state.kept = [
    { kind: 'picture', step: 'meet-the-cat', words: 'The cat in the box' },
    { kind: 'word', ref: 'quantum-mechanics/superposition', words: 'Superposition', memory: memory(2) },
    { kind: 'note', step: 'superposition', words: 'The word for it', note: 'Ask why nobody sees this with a real cat. Air?' },
    { kind: 'formula', step: 'square-rule', words: 'The square rule' },
    { kind: 'question', step: 'waiting', words: 'Another hour goes by', note: 'Each hour is a fresh start.', memory: memory(5) },
    { kind: 'source', ref: full.sources[0].id, words: full.sources[0].title },
  ].map((one: any, n) => ({ ...one, id: `${one.kind}:${CAT}:${one.ref ?? one.step}`, lesson: CAT, at: now - n * DAY }));
  return state;
}
export const saved = (state: unknown): string => JSON.stringify({ app: 'nemwer', version: 1, state });

if (process.argv[1] === fileURLToPath(import.meta.url)) {
  const out = process.argv[2] ?? 'example';
  const write = (name: string, text: string) => {
    mkdirSync(dirname(join(out, name)), { recursive: true });
    writeFileSync(join(out, name), text);
  };
  for (const [name, value] of Object.entries(files)) write(`data/${name}.json`, JSON.stringify(value));
  write('alex.json', saved(alex(Date.now())));
}

import { describe, expect, it } from 'vitest';
import { called, chapterFile, cuts, drawing, enrichSource, folderOf, parseCsvLine, parsePaperMetaCsv, placeLesson, prepareLesson, searchEntries, shelf, subjectFile, typeset, works } from '../../scripts/content.mjs';

const lesson = (id: string, more: object = {}) => ({
  id, title: id, short: id, goal: `Goal of ${id}`, level: 'foundations', state: 'ready', teaches: [], needs: [], minutes: 5, ...more,
});
const index = {
  format: 'nemwer-index/1',
  subjects: [
    { id: 'maths', title: 'Mathematics', area: 'Maths and physics', line: 'Numbers.', units: [] },
    {
      id: 'physics', title: 'Physics', area: 'Maths and physics', line: 'Light.',
      units: [
        {
          id: 'light', title: 'Light', question: 'What is light?', summary: '…', animal: { model: 'frog', name: 'Frog', story: '…', source: { id: 'x', title: 'X' } },
          lessons: [
            lesson('physics/late', { needs: ['physics/shadow'], teaches: ['physics/colour'] }),
            lesson('physics/shadow', { teaches: ['physics/shadow'], needs: ['maths/lines'] }),
            lesson('physics/next', { state: 'planned', teaches: ['physics/next'] }),
          ],
          checkpoint: lesson('physics/light-checkpoint', { state: 'planned', teaches: ['physics/shadow'] }),
        },
      ],
    },
  ],
  concepts: {
    'maths/lines': { title: 'Lines', summary: 'Straight ones.', level: 'foundations', needs: [], related: [], aliases: [] },
    'physics/shadow': { title: 'Shadow', summary: 'Where light is missing.', level: 'foundations', needs: ['maths/lines'], related: [], aliases: ['physics/umbra'] },
    'physics/colour': { title: 'Colour', summary: 'What the eye makes of light.', level: 'core', needs: ['physics/shadow'], related: [], aliases: [] },
    'physics/next': { title: 'Next', summary: 'Later.', level: 'core', needs: [], related: [], aliases: [] },
  },
  models: { frog: { model: 'frog', title: 'Frog', figure: { folder: '/models/frog-1a2b', parts: 9 } }, cat: { model: 'cat', title: 'Cat' } },
};

describe('the shelf', () => {
  it('counts what is there and what can be opened', () => {
    expect(shelf(index).subjects.map(({ id, units, lessons, ready }: any) => [id, units, lessons, ready])).toEqual([['maths', 0, 0, 0], ['physics', 1, 4, 2]]);
  });
  it('knows the first lesson of each subject', () => {
    const [maths, physics] = shelf(index).subjects;
    expect(maths.first).toBeNull();
    expect(physics.first).toMatchObject({ lesson: { id: 'physics/shadow' }, unit: 'light' });
  });
  it('starts newcomers with a lesson that builds on nothing we teach', () => {
    expect(shelf(index).start).toMatchObject({ lesson: { id: 'physics/shadow' }, subject: 'physics', unit: 'light' });
    expect(shelf({ ...index, subjects: [] }).start).toBeNull();
  });
});

describe('a subject', () => {
  const physics = subjectFile(index, 'physics');
  const [light] = physics.units;
  it('holds only what lists need, because a subject can have sixty chapters', () => {
    expect(Object.keys(physics).sort()).toEqual(['area', 'id', 'line', 'title', 'units']);
    expect(light).toEqual({
      id: 'light', title: 'Light', level: 'foundations', animal: { model: 'frog', name: 'Frog', called: 'the frog', figure: { folder: '/models/frog-1a2b', parts: 9 } },
      lessons: [
        { id: 'physics/late', title: 'physics/late', level: 'foundations', state: 'ready', minutes: 5, after: ['physics/shadow'] },
        { id: 'physics/shadow', title: 'physics/shadow', level: 'foundations', state: 'ready', minutes: 5, after: [] },
        { id: 'physics/next', title: 'physics/next', level: 'foundations', state: 'planned', minutes: 5, after: [] },
      ],
      checkpoint: { id: 'physics/light-checkpoint', title: 'physics/light-checkpoint', level: 'foundations', state: 'planned', minutes: 5, after: ['physics/shadow'] }, // what it asks about
    });
    expect(shelf(index).start?.lesson).toEqual(light.lessons[1]);
  });
  it('gives a chapter the level that most of its lessons have, and the lower one of two', () => {
    const levels = (...given: string[]) => {
      const units = [{ ...index.subjects[1]!.units[0], lessons: given.map((level, n) => lesson(`physics/${n}`, { level })) }];
      return subjectFile({ ...index, subjects: [{ ...index.subjects[1], units }] }, 'physics').units[0].level;
    };
    expect(levels('core', 'advanced', 'advanced')).toBe('advanced');
    expect(levels('expert', 'core', 'expert', 'core')).toBe('core');
  });
});

describe('a chapter', () => {
  const light = chapterFile(index, 'physics', 'light');
  it('tells the whole story of its animal', () => {
    expect(light).toMatchObject({ id: 'light', subject: 'physics', title: 'Light', question: 'What is light?', level: 'foundations', animal: { name: 'Frog', called: 'the frog', story: '…', source: { id: 'x' } } });
  });
  it('says what a lesson builds on: other lessons, or an idea that none teaches yet', () => {
    const [late, shadow] = light.lessons;
    expect(late.builds_on).toEqual([{ title: 'physics/shadow', lesson: 'physics/shadow', unit: 'light', ready: true }]);
    expect(shadow.builds_on).toEqual([{ title: 'Lines' }]);
  });
  it('says what a lesson leads to: first in this chapter, then in this subject, then elsewhere', () => {
    const more = (id: string, subject: string) => ({ id: `${subject}-${id}`, title: id, question: '', summary: '', animal: { model: 'x', name: 'X', story: '', source: {} }, lessons: [lesson(`${subject}/${id}`, { needs: ['physics/shadow'] })] });
    const [maths, physics] = index.subjects;
    const big = { ...index, subjects: [{ ...maths, units: [more('far', 'maths')] }, { ...physics, units: [more('second', 'physics'), ...physics!.units, more('third', 'physics'), more('fourth', 'physics')] }] };
    const to = (one: any) => chapterFile(one, 'physics', 'light').lessons[1].leads_to.map(({ title }: any) => title);
    expect(to(index)).toEqual(['physics/late']);
    expect(to(big)).toEqual(['physics/late', 'physics/second', 'physics/third', 'physics/fourth']); // four at most, so the one of mathematics is left out
  });
  it('knows no other lesson for something that a lesson teaches itself', () => {
    const [one] = index.subjects[1]!.units;
    const both = { ...one, lessons: [lesson('physics/both', { teaches: ['physics/shadow', 'physics/colour'], needs: ['physics/shadow'] })], checkpoint: undefined };
    const [card] = chapterFile({ ...index, subjects: [{ ...index.subjects[1], units: [both] }] }, 'physics', 'light').lessons;
    expect([card.builds_on, card.leads_to]).toEqual([[], []]);
  });
});

it('names an animal in the middle of a sentence', () => {
  expect(['Cat', 'House mouse', 'European eel', 'New Caledonian crow', 'Cuvier’s beaked whale'].map(called)).toEqual(['the cat', 'the house mouse', 'the European eel', 'the New Caledonian crow', 'the Cuvier’s beaked whale']);
});

it('puts a lesson into its chapter, and names the ideas that it teaches', () => {
  const made = placeLesson(index, { id: 'physics/late', unit: 'light', teaches: ['physics/colour'] });
  expect(made.subject).toEqual({ id: 'physics', title: 'Physics' });
  expect(made.chapter).toEqual(subjectFile(index, 'physics').units[0]);
  expect(made.ideas).toEqual([{ id: 'physics/colour', title: 'Colour', summary: 'What the eye makes of light.' }]);
});

it('searches subjects, chapters, lessons and ideas with their other names', () => {
  const entries = searchEntries(index);
  const of = (kind: string) => entries.filter((entry: any) => entry.kind === kind).map((entry: any) => entry.title);
  expect(of('subject')).toEqual(['Mathematics', 'Physics']);
  expect(of('chapter')).toEqual(['Light']);
  expect(of('lesson')).toEqual(['physics/late', 'physics/shadow', 'physics/next', 'physics/light-checkpoint']);
  expect(entries.find((entry: any) => entry.title === 'Shadow')).toMatchObject({ kind: 'idea', id: 'physics/shadow', within: 'physics/shadow', ready: true, words: 'Where light is missing. umbra' });
});

describe('a drawing', () => {
  it('gets ids of its own, and still knows the names of its parts', () => {
    const svg = drawing('<?xml version="1.0"?>\n<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 9 9"><title>T</title><g id="leaf" fill="url(#g)"/><use href="#leaf"/></svg>', 'plant');
    expect(svg).toBe('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 9 9"><g id="plant-leaf" data-part="leaf" fill="url(#plant-g)"/><use href="#plant-leaf"/></svg>');
  });
  it.each(['<svg><script>x</script></svg>', '<svg onload="x"/>', '<svg><image href="https://example.com/x.png"/></svg>', '<svg><foreignObject/></svg>'])('is refused when it could do more than draw: %s', (svg) => {
    expect(() => drawing(svg, 'x')).toThrow();
  });
});

it('puts drawings into the lesson and lists the other files', () => {
  const given = {
    id: 'physics/shadow', steps: [
      { id: 'a', visual: { type: 'image', file: 'lessons/physics/shadow/tree.svg', alt: 'A tree' } },
      { id: 'b', visual: { type: 'image', file: 'lessons/physics/shadow/photo.webp', alt: 'A photo' }, exercise: { type: 'label', figure: { file: 'lessons/physics/shadow/tree.svg', alt: 'A tree' }, places: [] } },
      { id: 'c', visual: { type: 'model', model: 'cat', file: 'models/cat/model.glb', poster: 'models/cat/poster.webp' } },
    ],
  };
  const { lesson: made, files } = prepareLesson(given, () => '<svg viewBox="0 0 1 1"><g id="leaf"/></svg>', { cat: 'models/cat-77aa' });
  expect(made.steps[0].visual).toEqual({ type: 'image', svg: expect.stringContaining('data-part="leaf"'), alt: 'A tree' });
  expect(made.steps[1].exercise.figure.svg).toContain('<svg');
  expect(made.steps[1].visual.file).toBe('/data/lessons/physics/shadow/photo.webp');
  expect(made.steps[2].visual).toMatchObject({ file: '/models/cat-77aa/model.glb', poster: '/models/cat-77aa/poster.webp' });
  expect(files.sort()).toEqual(['lessons/physics/shadow/photo.webp', 'models/cat/model.glb', 'models/cat/poster.webp']);
});

describe('the pictures of a figure', () => {
  it('lie in a folder whose name changes with them, so that browsers can keep them for good', () => {
    const one = folderOf('cat', [Buffer.from('a'), Buffer.from('b')]);
    expect(one).toMatch(/^models\/cat-[0-9a-f]{8}$/);
    expect(folderOf('cat', [Buffer.from('a'), Buffer.from('b')])).toBe(one);
    expect(folderOf('cat', [Buffer.from('a'), Buffer.from('c')])).not.toBe(one);
  });
  it('are cut out of a sheet with six in a row, the raw stone first', () => {
    const made = cuts(2400, 1000, 11);
    expect(made).toHaveLength(12);
    expect(made[0]).toEqual({ left: 0, top: 0, width: 400, height: 500 });
    expect(made[7]).toEqual({ left: 400, top: 500, width: 400, height: 500 });
    expect(cuts(2400, 500, 5)).toHaveLength(6);
  });
  it('must have the shape that the number of parts asks for', () => {
    expect(() => cuts(2400, 1100, 12)).toThrow('3 rows');
  });
});

it('lists every work once for each subject, with the lessons that use it', () => {
  const source = (number: number, id: string) => ({ number, id, title: id.toUpperCase(), licence: 'CC-BY-4.0', evidence: [{ id: 'e', says: [] }], adapted: null });
  const made = works([
    { id: 'physics/a', title: 'A', sources: [source(1, 'one'), source(2, 'two')] },
    { id: 'physics/b', title: 'B', sources: [source(1, 'two')] },
    { id: 'maths/c', title: 'C', sources: [source(1, 'two')] },
  ]);
  expect(made.map((work: any) => [work.subject, work.id, work.lessons.map((l: any) => l.id)])).toEqual([
    ['physics', 'one', ['physics/a']],
    ['physics', 'two', ['physics/a', 'physics/b']],
    ['maths', 'two', ['maths/c']],
  ]);
  expect(made[0].evidence).toBeUndefined();
});

describe('typesetting', () => {
  it('turns straight quotes into real ones', () => {
    expect(typeset(`"Heads or tails?" doesn't matter ("yet"), said the 'expert'.`)).toBe('“Heads or tails?” doesn’t matter (“yet”), said the ‘expert’.');
  });
  it('knows where a quote began, also when the text is cut into pieces', () => {
    const pieces = [{ type: 'text', text: 'It is "' }, { type: 'term', text: "Ann's word", term: 'word' }, { type: 'text', text: '"' }, { type: 'cite', source: 1, evidence: 'x' }, { type: 'text', text: ' "or not".' }];
    expect(typeset(pieces)).toEqual([{ type: 'text', text: 'It is “' }, { type: 'term', text: 'Ann’s word', term: 'word' }, { type: 'text', text: '”' }, { type: 'cite', source: 1, evidence: 'x' }, { type: 'text', text: ' “or not”.' }]);
  });
  it('keeps two numbers with a hyphen on one line', () => {
    expect(typeset([{ type: 'text', text: 'A 50-50 coin, a well-known one' }])).toEqual([{ type: 'text', text: 'A 50\u2060-\u206050 coin, a well-known one' }]);
    expect(typeset({ checked: '2026-12-23' })).toEqual({ checked: '2026-12-23' });
  });
  it('leaves addresses, formulas and the words of others as they are', () => {
    const others = { link: "https://x.org/it's", quote: `He's "right"`, credit_lines: [`It's "ours"`], mathml: '<mi a="b"/>', nested: { say: "it's" } };
    expect(typeset(others)).toEqual({ ...others, nested: { say: 'it’s' } });
  });
});

describe('paper metadata enrichment', () => {
  it('parses RFC-4180 CSV lines with quoted commas and escaped quotes', () => {
    expect(parseCsvLine('"Quantum, ""Cat""",10.1038/S41586-025-09917-9,pmc12823444,1')).toEqual([
      'Quantum, "Cat"',
      '10.1038/S41586-025-09917-9',
      'pmc12823444',
      '1',
    ]);
  });

  it('maps lowercase DOI to normalized pmc and tier and enriches sources', () => {
    const csv = [
      'title,doi,pmc,tier',
      '"Matter-wave, paper",10.1038/S41586-025-09917-9,pmc12823444,1',
      'No pmc paper,10.1000/xyz,,2',
      'Empty row,,,',
    ].join('\n');
    const meta = parsePaperMetaCsv(csv);
    expect(meta.get('10.1038/s41586-025-09917-9')).toEqual({ pmc: 'PMC12823444', tier: '1' });
    expect(meta.get('10.1000/xyz')).toEqual({ tier: '2' });
    expect(enrichSource({ id: 'p', doi: 'https://doi.org/10.1038/s41586-025-09917-9' }, meta)).toEqual({
      id: 'p',
      doi: 'https://doi.org/10.1038/s41586-025-09917-9',
      pmc: 'PMC12823444',
      tier: '1',
    });
    expect(enrichSource({ id: 'other', doi: '10.9999/missing' }, meta)).toEqual({ id: 'other', doi: '10.9999/missing' });
  });
});

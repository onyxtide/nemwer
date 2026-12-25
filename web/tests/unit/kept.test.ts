import { describe, expect, it } from 'vitest';
import type { Blocks, Exercise, Lesson, Step } from '../../src/lib/content';
import type { Kept } from '../../src/lib/state';
import { cardFor, questionFor, solution, worksIn } from '../../src/lib/kept';
import { plain } from '../../src/lib/text';

const say = (text: string): Blocks => [{ type: 'paragraph', content: [{ type: 'text', text }] }];
const formula: Blocks = [{ type: 'formula', tex: 'a^2', mathml: '<math/>', say: 'a squared' }];
const make = (value: object): Exercise => ({ ask: say('Ask?'), ...value }) as unknown as Exercise;
const step = (id: string, more: object = {}): Step => ({ id, title: `Title of ${id}`, text: say(`Text of ${id}.`), challenge: false, unsettled: false, ...more }) as Step;

const picture = { type: 'image', alt: 'A cat in a box' };
const lesson = {
  id: 'q/cat',
  title: 'The cat',
  terms: { superposition: { term: 'superposition', means: say('Several states at once.') } },
  ideas: [{ id: 'q/born-rule', title: 'The Born rule', summary: 'Square the amplitude.' }],
  cards: [{ id: 'what', concept: 'q/superposition', ask: say('What is it?'), answer: say('A combination.') }],
  sources: [{ id: 'schroedinger', title: 'The present situation', evidence: [{ id: 'a', says: say('A cat is in a box.') }, { id: 'b', says: say('He called it ridiculous.') }] }],
  steps: [
    step('look', { visual: picture }),
    step('rule', { text: [...say('Square it.'), ...formula] }),
    step('ask', { visual: picture, exercise: make({ type: 'number', answer: 25, unit: '%', tolerance: 0, right: say('Half of a half.') }) }),
    step('note'),
  ],
} as unknown as Lesson;
const kept = (kind: Kept['kind'], more: object): Kept => ({ id: 'x', kind, lesson: 'q/cat', words: 'Words', at: 0, ...more });
const read = (item: Kept) => {
  const question = questionFor(item, lesson);
  return question && [plain(question.ask), plain(question.answer), question.visual ? 'with picture' : ''];
};

describe('a saved thing as a question', () => {
  it.each([
    ['a word', kept('word', { ref: 'superposition', words: 'superposition' }), ['What does “superposition” mean?', 'Several states at once.', '']],
    ['an idea', kept('word', { ref: 'q/born-rule', words: 'The Born rule' }), ['What is this about: The Born rule?', 'Square the amplitude.', '']],
    ['a picture', kept('picture', { step: 'look' }), ['What does this picture show?', 'Text of look.', 'with picture']],
    ['a formula', kept('formula', { step: 'rule' }), ['Which formula belongs to “Title of rule”?', 'Square it. a squared', '']],
    ['a question with a picture', kept('picture', { step: 'ask' }), ['Ask?', '25%. Half of a half.', 'with picture']],
    ['a step', kept('note', { step: 'note' }), ['What did this step say: Title of note?', 'Text of note.', '']],
    ['a review card', kept('question', { ref: 'what' }), ['What is it?', 'A combination.', '']],
    ['a work', kept('source', { ref: 'schroedinger' }), ['What is in “The present situation”?', 'A cat is in a box. He called it ridiculous.', '']],
  ])('%s', (_, item, question) => {
    expect(read(item)).toEqual(question);
  });

  it('brings the words that somebody wrote themselves', () => {
    expect(questionFor(kept('note', { step: 'note', note: 'Ask why.' }), lesson)!.note).toBe('Ask why.');
  });

  it.each([kept('word', { ref: 'gone' }), kept('note', { step: 'gone' }), kept('source', { ref: 'gone' }), kept('question', { ref: 'gone' }), kept('note', {})])('is nothing when the lesson no longer has it: %#', (item) => {
    expect(questionFor(item, lesson)).toBeNull();
  });
});

describe('the question behind a key of the reviews', () => {
  it('is a card of the lesson, or something saved', () => {
    expect(plain(cardFor('q/cat#what', [], lesson)!.ask)).toBe('What is it?');
    expect(plain(cardFor('kept:x', [kept('word', { ref: 'superposition', words: 'superposition' })], lesson)!.answer)).toBe('Several states at once.');
  });
  it('is nothing when there is no such card', () => {
    expect(cardFor('q/cat#gone', [], lesson)).toBeNull();
    expect(cardFor('kept:gone', [], lesson)).toBeNull();
  });
});

describe('the works behind an answer', () => {
  it('stand there once each, with every fact that comes from them', () => {
    const cite = (source: number, evidence: string) => ({ type: 'cite' as const, source, evidence });
    const answer: Blocks = [
      { type: 'paragraph', content: [{ type: 'text', text: 'One' }, cite(2, 'a'), cite(3, 'b')] },
      { type: 'list', items: [[{ type: 'strong', content: [cite(2, 'c')] }], [cite(2, 'a')]] },
    ];
    expect(worksIn(answer)).toEqual([{ source: 2, evidence: ['a', 'c'] }, { source: 3, evidence: ['b'] }]);
    expect(worksIn(say('No source.'))).toEqual([]);
  });
});

describe('the answer to an exercise', () => {
  it.each([
    ['choice', make({ type: 'choice', options: [{ text: say('No'), correct: false, say: say('Why not.') }, { text: say('Yes'), correct: true, say: say('Because.') }] }), 'Yes. Because.'],
    ['choice between pictures', make({ type: 'choice', options: [{ picture: { alt: 'Two hills' }, correct: true, say: say('Two of them.') }] }), 'Two hills. Two of them.'],
    ['predict', make({ type: 'predict', change: say('Hotter.'), items: [{ text: say('Speed'), goes: 'up', say: say('1') }, { text: say('Mass'), goes: 'same', say: say('2') }] }), 'Speed goes up, Mass stays the same'],
    ['number', make({ type: 'number', answer: 9.81, unit: 'm/s²', tolerance: 0 }), '9.81 m/s²'],
    ['fill', make({ type: 'fill', text: [{ type: 'paragraph', content: [{ type: 'text', text: 'The ' }, { type: 'gap', index: 1 }, { type: 'text', text: ' eats the ' }, { type: 'gap', index: 0 }, { type: 'text', text: '.' }] }], gaps: ['mouse', 'cat'], tiles: [], right: say('Always.') }), 'The cat eats the mouse. Always.'],
    ['order', make({ type: 'order', items: [{ text: say('First') }, { text: say('Second'), say: say('Why.') }] }), 'First, Second'],
    ['sort', make({ type: 'sort', groups: [{ name: 'Fish', items: [{ key: 'a', text: say('Shark') }, { key: 'b', text: say('Eel') }] }, { name: 'Other', items: [{ key: 'c', text: say('Whale') }] }] }), 'Fish: Shark, Eel, Other: Whale'],
    ['label', make({ type: 'label', figure: { alt: '' }, places: [{ part: 'a', name: 'Root', find: 'below the ground' }] }), 'Root: below the ground'],
    ['spot a line', make({ type: 'spot', lines: [{ text: say('Fine'), correct: false, say: say('x') }, { text: say('Wrong sign'), correct: true, say: say('It is minus.') }] }), 'Wrong sign. It is minus.'],
    ['spot a place', make({ type: 'spot', figure: { alt: '' }, places: [{ part: 'a', find: 'the left wing', correct: true, say: say('Too short.') }] }), 'The left wing. Too short.'],
    ['formula', make({ type: 'formula', answer: '2*x', symbols: {}, right: say('Two times x.') }), 'Two times x.'],
    ['explore', make({ type: 'explore', controls: [{ id: 't', label: 'Hours', unit: 'h', from: 0, to: 5, step: 1, start: 0 }], values: [], readouts: [], goal: [], solution: { t: 2 }, right: say('After two hours.') }), 'Hours: 2 h. After two hours.'],
  ])('%s', (_, exercise, words) => {
    expect(plain(solution(exercise))).toBe(words);
  });
});

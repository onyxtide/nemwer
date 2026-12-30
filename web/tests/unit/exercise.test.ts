import { readFileSync } from 'node:fs';
import { describe, expect, it } from 'vitest';
import type { Exercise } from '../../src/lib/content';
import { answerOf, blank, check, isReady, keepRight, mixed, problem, readNumber } from '../../src/lib/exercise';

const say = (text: string) => [{ type: 'paragraph', content: [{ type: 'text', text }] }];
const read = (piece: any): string => piece.text ?? piece.content.map(read).join('');
const words = (blocks: any) => blocks.map((all: any) => all.map((block: any) => block.content.map(read).join('')).join(' '));
const make = (value: object): Exercise => ({ ask: say('?'), right: say('Right.'), ...value }) as unknown as Exercise;

const choice = make({ type: 'choice', pick: 'one', options: [{ text: say('A'), correct: false, say: say('No.') }, { text: say('B'), correct: true, say: say('Yes.') }, { text: say('C'), correct: false, say: say('Nor this.'), mixes_up: ['x/y'] }] });
const many = make({ type: 'choice', pick: 'many', options: [{ text: say('A'), correct: true, say: say('It fits.') }, { text: say('B.'), correct: false, say: say('It does not.') }, { text: say('C'), correct: true, say: say('It fits too.') }] });
const predict = make({ type: 'predict', change: say('Hotter.'), items: [{ text: say('one'), goes: 'up', say: say('1') }, { text: say('two'), goes: 'down', say: say('2') }] });
const number = make({ type: 'number', answer: 36, unit: '%', tolerance: 0.5, wrong: [{ answer: 60, say: say('Square it.') }] });
const formula = make({ type: 'formula', answer: '2^(-t)', symbols: { t: { means: 'hours', from: 0, to: 10 } }, wrong: [{ answer: '2^t', say: say('It grows.') }] });
const fill = make({ type: 'fill', text: [], gaps: ['a', 'b'], tiles: ['a', 'b', 'c'], wrong: [{ tile: 'c', gap: 'b', say: say('Not c.') }, { gap: 'a', say: say('This gap is for a.') }] });
const order = make({ type: 'order', items: ['1', '2', '3', '4'].map((n) => ({ text: say(n), say: say(`Why ${n} comes next.`) })) });
const sort = make({ type: 'sort', groups: [{ name: 'Fish', items: [{ key: 'shark', text: say('Shark'), say: say('Cartilage.') }] }, { name: 'Not fish', items: [{ key: 'whale', text: say('Whale'), say: say('Milk.') }, { key: 'squid', text: say('Squid'), say: say('No bones.') }] }] });
const label = make({ type: 'label', figure: { alt: '' }, places: [{ part: 'r', name: 'Roots', find: '', say: say('It is dark here.') }, { part: 's', name: 'Stem', find: '', say: say('A pipe and a pole.') }], extra: ['Seed'] });
const spot = make({ type: 'spot', lines: [{ text: say('1'), correct: false, say: say('Fine.') }, { text: say('2'), correct: true, say: say('Here.') }] });
const explore = make({ type: 'explore', controls: [{ id: 't', label: 'Hours', from: 0, to: 5, step: 0.25, start: 1 }], values: [{ name: 'asleep', formula: '1 - 2^(-t)' }], readouts: [], goal: ['abs(asleep - 0.75) < 0.01'], wrong: [{ when: 't < 2', say: say('Too early.') }, { when: 't > 2', say: say('Too late.') }] });

describe('an exercise before the answer', () => {
  it.each([
    [choice, []], [predict, [null, null]], [number, ''], [formula, ''], [fill, [null, null]], [order, []], [sort, {}], [label, [null, null]], [spot, null], [explore, { t: 1 }],
  ] as [Exercise, unknown][])('starts empty: %#', (exercise, empty) => {
    expect(blank(exercise)).toEqual(empty);
    expect(isReady(exercise, blank(exercise))).toBe(exercise.type === 'explore');
  });
  it.each([
    [choice, [1]], [predict, ['up', 'same']], [number, '36'], [formula, '2'], [fill, [0, 2]], [order, [0, 1, 2, 3]], [sort, { shark: 0, whale: 0, squid: 1 }], [label, ['Stem', 'Seed']], [spot, 0],
  ] as [Exercise, any][])('is ready once every part has an answer: %#', (exercise, draft) => {
    expect(isReady(exercise, draft)).toBe(true);
  });
  it.each([[predict, ['up', null]], [fill, [0, null]], [order, [0, 1]], [sort, { shark: 0 }], [label, ['Stem', null]], [number, '  ']] as [Exercise, any][])('is not ready with a gap: %#', (exercise, draft) => {
    expect(isReady(exercise, draft)).toBe(false);
  });
});

describe('checking', () => {
  it.each([
    [choice, [1], true, ['Yes.']],
    [choice, [2], false, ['Nor this.']],
    [predict, ['up', 'down'], true, []],
    [number, '36 %', true, ['Right.']],
    [number, '60', false, ['Square it.']],
    [formula, '1/2^t', true, ['Right.']],
    [formula, '2^t', false, ['It grows.', 'Try it with t = 1. Your formula gives 2, and it should be 0.5.']],
    [fill, [0, 1], true, ['Right.']],
    [fill, [0, 2], false, ['c: Not c.']],
    [fill, [1, 0], false, ['b: This gap is for a.']],
    [order, [0, 1, 2, 3], true, ['Right.']],
    [order, [1, 0, 2, 3], false, ['“2” before “1”: Why 2 comes next.']],
    [sort, { shark: 0, whale: 1, squid: 1 }, true, []],
    [label, ['Roots', 'Stem'], true, ['Right.']],
    [label, ['Roots', 'Seed'], false, ['Point 2: A pipe and a pole.']],
    [spot, 1, true, ['Here.']],
    [explore, { t: 2 }, true, ['Right.']],
    [explore, { t: 1 }, false, ['Too early.']],
  ] as [Exercise, any, boolean, string[]][])('%#', (exercise, draft, right, texts) => {
    const result = check(exercise, draft);
    expect(result.right).toBe(right);
    expect(words(result.say)).toEqual(texts);
  });

  it('gives the texts of a prediction and of groups to their items', () => {
    expect(words(check(predict, ['down', 'down']).items)).toEqual(['1', '2']);
    expect(check(predict, ['down', 'down']).parts).toEqual([false, true]);
    expect(words(check(sort, { shark: 0, whale: 0, squid: 1 }).items)).toEqual(['Cartilage.', 'Milk.', 'No bones.']);
  });
  it('names what each reply is about when there are several', () => {
    expect(words(check(many, [1, 0]).say)).toEqual(['A: It fits.', 'B. It does not.']);
  });
  it('tells after the right answer why the others are wrong', () => {
    expect(words(check(choice, [1]).others)).toEqual(['A: No.', 'C: Nor this.']);
    expect(words(check(number, '36').others)).toEqual(['60%: Square it.']);
    expect(words(check(formula, '2^(-t)').others)).toEqual(['2^t: It grows.']);
    expect(check(choice, [2]).others).toEqual([]);
    expect(check(fill, [0, 1]).others).toEqual([]);
  });
  it('says when nothing is wrong but something is missing', () => {
    const result = check(many, [0]);
    expect(result).toMatchObject({ right: false, missing: true });
  });
  it('names the ideas that a wrong answer belongs to', () => {
    expect(check(choice, [2]).mixes).toEqual(['x/y']);
    expect(check(choice, [0]).mixes).toEqual([]);
  });
});

describe('after "Not quite"', () => {
  it.each([
    [choice, [2], []],
    [many, [0], [0]],
    [many, [0, 1], []],
    [predict, ['up', 'up'], ['up', null]],
    [number, '60', '60'],
    [fill, [0, 2], [0, null]],
    [order, [0, 2, 1, 3], [0]],
    [sort, { shark: 0, whale: 0, squid: 1 }, { shark: 0, squid: 1 }],
    [label, ['Roots', 'Seed'], ['Roots', null]],
    [spot, 0, null],
    [explore, { t: 1 }, { t: 1 }],
  ] as [Exercise, any, any][])('the right pieces stay: %#', (exercise, draft, left) => {
    expect(keepRight(exercise, draft, check(exercise, draft))).toEqual(left);
  });
});

describe('the order of the pieces', () => {
  const seeds = Array.from({ length: 40 }, (_, n) => n);
  it('is mixed, holds every piece once, and is the same for the same visit', () => {
    for (const [exercise, size] of [[choice, 3], [fill, 3], [order, 4], [sort, 3], [label, 3]] as [Exercise, number][]) {
      const all = seeds.map((seed) => mixed(exercise, seed));
      expect(new Set(all.map(String)).size).toBeGreaterThan(1);
      for (const one of all) expect([...one].sort()).toEqual(Array.from({ length: size }, (_, n) => n));
      expect(mixed(exercise, 7)).toEqual(mixed(exercise, 7));
    }
  });
  it('never starts solved', () => {
    for (const seed of seeds) expect(mixed(order, seed)).not.toEqual([0, 1, 2, 3]);
  });
  it('stays as written when the lesson wants that', () => {
    for (const seed of seeds) expect(mixed({ ...choice, keep_order: true } as Exercise, seed)).toEqual([0, 1, 2]);
  });
  it('leaves two pieces in one order at least', () => {
    expect(mixed(make({ type: 'order', items: [{ text: say('1') }, { text: say('2') }] }), 3)).toEqual([1, 0]);
  });
});

describe('a typed number', () => {
  it.each([
    ['36', 36], [' 36 % ', 36], ['36%', 36], ['0.36', 0.36], ['0,36', 0.36], ['1,5', 1.5], ['1,234', 1234], ['1,234.5', 1234.5], ['0,125', 0.125], ['12 000', 12000], ['−5', -5], ['–5', -5],
    ['3×10^8', 3e8], ['3e8', 3e8], ['1/4', 0.25], ['.5', 0.5], ['+7', 7],
  ])('%s is %d', (text, value) => expect(readNumber(text, '%')).toBeCloseTo(value, 10));
  it.each(['', 'abc', '1.2.3', '3 cats', '5 5 %%', '1/0'])('"%s" is none', (text) => expect(readNumber(text, '%')).toBeNull());
  it('may carry its unit', () => {
    expect(readNumber('8.3 minutes', 'minutes')).toBe(8.3);
    expect(readNumber('8.3minutes', 'minutes')).toBe(8.3);
    expect(readNumber('20 °C', '°C')).toBe(20);
  });
});

describe('an answer that cannot be read', () => {
  it('is no wrong answer', () => {
    expect(problem(number, 'many')).toMatch(/number/);
    expect(problem(number, '12')).toBeNull();
    expect(problem(formula, '2^(')).toMatch(/not finished/);
    expect(problem(formula, '2^(-t)')).toBeNull();
    expect(problem(formula, 'z + 1')).toMatch(/z/);
    expect(problem(choice, [1])).toBeNull();
  });
});

it('agrees with the shared examples of the checks', () => {
  const { exercises } = JSON.parse(readFileSync(new URL('../../../tools/tests/vectors/marking.json', import.meta.url), 'utf8'));
  expect(exercises.length).toBeGreaterThan(10);
  for (const { exercise } of exercises) expect(() => mixed({ options: [], items: [], ...exercise }, 1)).not.toThrow();
});

it('turns a draft into the answer that the marking reads', () => {
  expect(answerOf(fill, [0, 2])).toEqual(['a', 'c']);
  expect(answerOf(sort, { shark: 1, whale: 1, squid: 0 })).toEqual([['squid'], ['shark', 'whale']]);
  expect(answerOf(number, '0,5')).toBe(0.5);
});

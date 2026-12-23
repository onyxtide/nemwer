import { describe, expect, it } from 'vitest';
import type { Choice, Fill, NumberAnswer, Predict, Step } from '../../src/lib/content';
import { again, answerTo, attempt, kindOf, knewIt, openHint, put, startAt } from '../../src/lib/play';

const say = (text: string) => [{ type: 'paragraph' as const, content: [{ type: 'text' as const, text }] }];
const choice: Choice = {
  type: 'choice',
  ask: say('Which?'),
  hints: [say('one'), say('two')],
  options: [
    { text: say('a'), correct: true, say: say('Yes') },
    { text: say('b'), correct: false, say: say('No') },
  ],
};
const number: NumberAnswer = { type: 'number', ask: say('How many?'), answer: 36, tolerance: 0.5, right: say('Yes'), otherwise: say('No') };
const fill: Fill = { type: 'fill', ask: say('Fill'), text: [], gaps: ['a', 'b'], tiles: ['a', 'b', 'c'], right: say('Yes'), otherwise: say('No') };
const predict: Predict = { type: 'predict', ask: say('What?'), change: say('More'), items: [{ text: say('x'), goes: 'up', say: say('because') }, { text: say('y'), goes: 'down', say: say('therefore') }] };

describe('one attempt', () => {
  it('starts empty', () => {
    expect(attempt(choice, 3)).toEqual({ draft: [], result: null, note: null, hints: 0, tries: 0, seed: 3 });
  });
  it('counts a wrong answer, and shows why', () => {
    const wrong = answerTo(choice, put(attempt(choice, 0), [1]));
    expect(wrong.tries).toBe(1);
    expect(wrong.result).toMatchObject({ right: false, say: [say('No')] });
  });
  it('takes the panel away when the answer changes', () => {
    const wrong = answerTo(choice, put(attempt(choice, 0), [1]));
    expect(put(wrong, [0]).result).toBeNull();
    expect(put(wrong, [0]).tries).toBe(1);
  });
  it('leaves a right answer as it is', () => {
    const right = answerTo(choice, put(attempt(choice, 0), [0]));
    expect(right.result?.right).toBe(true);
    expect(put(right, [1])).toBe(right);
  });
  it('does not count something that is no number yet', () => {
    const unclear = answerTo(number, put(attempt(number, 0), 'many'));
    expect(unclear).toMatchObject({ tries: 0, result: null });
    expect(unclear.note).toMatch(/Type a number/);
    expect(put(unclear, '36').note).toBeNull();
  });
  it('keeps what was right for the second try', () => {
    const wrong = answerTo(fill, put(attempt(fill, 0), [0, 2]));
    expect(again(fill, wrong)).toMatchObject({ draft: [0, null], result: null, tries: 1 });
  });
  it('opens one hint after the other, and no more than there are', () => {
    const one = openHint(choice, attempt(choice, 0));
    expect(one.hints).toBe(1);
    expect(openHint(choice, openHint(choice, one)).hints).toBe(2);
  });
});

describe('where a lesson starts', () => {
  const steps = [{ id: 'one' }, { id: 'two' }, { id: 'three' }];
  const record = { started: 1, at: 1, step: 'two', steps: {} };
  it('starts at the first step', () => expect(startAt(steps, '', undefined)).toBe(0));
  it('goes on where somebody left off', () => expect(startAt(steps, '', record)).toBe(1));
  it('follows the address first', () => expect(startAt(steps, 'three', record)).toBe(2));
  it('does not get lost with an address that is wrong', () => expect(startAt(steps, 'nine', record)).toBe(1));
  it('shows the end only to somebody who has been there', () => {
    expect(startAt(steps, 'done', { started: 1, at: 0, done: 5, steps: {} })).toBe(3);
    expect(startAt(steps, 'done', record)).toBe(1);
  });
});

describe('“I already know this”', () => {
  const right = answerTo(choice, put(attempt(choice, 0), [0]));
  const second = answerTo(choice, put(again(choice, answerTo(choice, put(attempt(choice, 0), [1]))), [0]));
  const wrong = answerTo(choice, put(attempt(choice, 0), [1]));
  it('takes right answers, with one slip', () => {
    expect(knewIt([right, right, right])).toBe(true);
    expect(knewIt([right, second, right])).toBe(true);
  });
  it('does not take more slips, open questions or hints', () => {
    expect(knewIt([second, second, right])).toBe(false);
    expect(knewIt([right, wrong, right])).toBe(false);
    expect(knewIt([right, { ...right, hints: 1 }, second])).toBe(false);
    expect(knewIt([right, undefined, right])).toBe(false);
  });
});

describe('what a bookmark keeps', () => {
  const step = (more: Partial<Step>): Step => ({ id: 's', title: 'S', text: [], challenge: false, unsettled: false, ...more });
  it('knows a picture, a formula, a question and a note', () => {
    expect(kindOf(step({ visual: { type: 'image', alt: 'A' }, exercise: choice }))).toBe('picture');
    expect(kindOf(step({ exercise: { type: 'formula', ask: [], answer: 'x', symbols: {} } }))).toBe('formula');
    expect(kindOf(step({ text: [{ type: 'formula', tex: 'x', mathml: '', say: 'x' }] }))).toBe('formula');
    expect(kindOf(step({ exercise: predict }))).toBe('question');
    expect(kindOf(step({}))).toBe('note');
  });
});

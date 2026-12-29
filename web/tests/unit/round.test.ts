import { describe, expect, it } from 'vitest';
import type { Due } from '../../src/lib/learn';
import { emptyState, type State } from '../../src/lib/state';
import { againWords, downWords, practice, progress, round, skyWords } from '../../src/lib/round';

const card = (key: string, due = 0): Due => ({ key, lesson: key.split('#')[0]!, memory: { due } });
const keys = (cards: Due[]) => cards.map(({ key }) => key);

describe('a round of reviews', () => {
  it('asks about another idea each time, as long as there is one', () => {
    const waiting = ['a/a#1', 'a/a#2', 'a/a#3', 'b/b#1', 'b/b#2'].map((key) => card(key));
    expect(keys(round(waiting))).toEqual(['a/a#1', 'b/b#1', 'a/a#2', 'b/b#2', 'a/a#3']);
  });

  it('takes the questions that wait the longest, and leaves the others for later', () => {
    const waiting = Array.from({ length: 30 }, (_, n) => card(`a/l${n}#1`, n));
    const cards = round(waiting);
    expect(cards).toHaveLength(20);
    expect(cards.at(-1)!.key).toBe('a/l19#1');
    expect(round(waiting, 3)).toHaveLength(3);
  });

  it('is empty when nothing waits', () => {
    expect(round([])).toEqual([]);
  });
});

describe('practice for two ideas that somebody mixes up', () => {
  const state: State = {
    ...emptyState(),
    cards: {
      'q/cat#one': { concept: 'q/superposition', due: 5 },
      'q/cat#two': { concept: 'q/superposition', due: 3 },
      'q/cat#other': { concept: 'q/amplitude', due: 1 },
      'q/mix#one': { concept: 'q/mixture', due: 9 },
      'q/mix#two': { concept: 'q/mixture', due: 8 },
    },
  };

  it('asks about the one and the other in turn, and about nothing else', () => {
    expect(keys(practice(state, ['q/mixture', 'q/superposition']))).toEqual(['q/mix#two', 'q/cat#two', 'q/mix#one', 'q/cat#one']);
  });

  it('is short', () => {
    expect(practice(state, ['q/mixture', 'q/superposition'], 2)).toHaveLength(2);
  });

  it('is empty when one of them has no questions, because nothing could be compared', () => {
    expect(practice(state, ['q/mixture', 'q/unknown'])).toEqual([]);
  });
});

describe('the way through a round', () => {
  const day = 86_400_000;
  const state: State = {
    ...emptyState(),
    cards: { 'a/a#1': { concept: 'a/x', due: 9 * day }, 'a/a#2': { concept: 'a/x', due: 0 }, 'a/a#3': { concept: 'a/x', due: 0 }, 'b/b#1': { concept: 'a/x', due: day + 600_000 } },
    kept: [{ id: 'word:b/b:x', kind: 'word', lesson: 'b/b', ref: 'x', words: 'X', at: 0, memory: { due: 5 * day } }],
  };
  it('lifts an idea with each question that comes back on another day', () => {
    const cards = ['a/a#1', 'a/a#2', 'b/b#1'].map((key) => card(key)).concat({ key: 'kept:word:b/b:x', lesson: 'b/b', memory: { due: 0 } });
    expect(progress(state, cards, day)).toEqual({ 'a/a': 0.5, 'b/b': 0.5 }); // the one that comes back in ten minutes is not lifted yet
  });
});

describe('a round shortly before midnight', () => {
  it('does not lift what was forgotten, and lifts the rest', () => {
    const late = new Date('2026-12-23T23:55:00').getTime();
    const cards = { 'a/a#1': { concept: 'a/x', due: late + 600_000, last: late }, 'b/b#1': { concept: 'b/x', due: late + 300_000, last: late } };
    expect(progress({ ...emptyState(), cards }, ['a/a#1', 'b/b#1'].map((key) => card(key)), late)).toEqual({ 'a/a': 0, 'b/b': 1 });
  });
});

describe('what the sky says', () => {
  it.each([
    [0, false, 'Every sun is up'],
    [0, true, 'Every sun is up again'],
    [1, false, 'One idea is sinking'],
    [2, true, 'Two ideas are sinking'],
    [40, false, '40 ideas are sinking'],
  ])('%d sinking, after a round: %s', (sinking, after, words) => {
    expect(skyWords(sinking, after)).toBe(words);
  });

  it.each([
    [[], ''],
    [[600_000], 'One card comes back in 10 minutes.'],
    [[600_000, 200_000], 'Two cards come back in 4 minutes.'],
    [[10], 'One card comes back in a minute.'],
    [[7_300_000], 'One card comes back in 2 hours.'],
  ])('says when a forgotten card comes again: %j', (waits, words) => {
    expect(againWords(waits.map((wait) => 1000 + wait), 1000)).toBe(words);
  });

  const idea = (title: string, days: number) => ({ title, days });
  it('names the ideas that come down next', () => {
    expect(downWords([idea('Slopes', 1), idea('Waves', 9), idea('Cell membranes', 1)])).toBe('The next to touch the horizon are Slopes and Cell membranes, tomorrow.');
    expect(downWords([idea('Slopes', 3), idea('Waves', 9)])).toBe('The next to touch the horizon is Slopes, in 3 days.');
  });
  it('names three of them at most', () => {
    expect(downWords(['A', 'B', 'C', 'D', 'E'].map((title) => idea(title, 2)))).toBe('The next to touch the horizon are A, B, C and two more, in 2 days.');
    expect(downWords(['A', 'B', 'C'].map((title) => idea(title, 2)))).toBe('The next to touch the horizon are A, B and C, in 2 days.');
  });
  it('says nothing about ideas that are down already, or when there are none', () => {
    expect(downWords([idea('Slopes', 0)])).toBe('');
    expect(downWords([])).toBe('');
  });
});

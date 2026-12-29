import { describe, expect, it } from 'vitest';
import { animalWords, buttonWords, stateWords } from '../../src/lib/chapter';
import { emptyState } from '../../src/lib/state';

const DAY = 86_400_000;
const now = new Date('2026-12-23T18:30:00').getTime();

describe('what stands next to the animal of a chapter', () => {
  const words = (known: number, total: number, more: { whole?: boolean; checkpoint?: string; ready?: number } = {}) =>
    animalWords({ known, total, whole: more.whole ?? false, ready: more.ready ?? total, checkpoint: more.checkpoint, called: 'the cat' });

  it('says at the start what there is to win', () => {
    expect(words(0, 8)).toEqual(['8 ideas to learn.', 'Each one polishes a part of the cat.']);
    expect(words(0, 1)).toEqual(['One idea to learn.', 'It polishes the whole cat.']);
  });
  it('counts down to the last part', () => {
    expect(words(3, 8)).toEqual(['You know 3 of 8 ideas.', 'Five more and the cat is complete.']);
    expect(words(7, 8)).toEqual(['You know 7 of 8 ideas.', 'One more and the cat is complete.']);
  });
  it('names the checkpoint when there is one, because that completes it', () => {
    expect(words(3, 8, { checkpoint: 'ready' })).toEqual(['You know 3 of 8 ideas.', 'Five more, and then the checkpoint completes the cat.']);
    expect(words(8, 8, { checkpoint: 'ready' })).toEqual(['You know all 8 ideas.', 'Now the checkpoint completes the cat.']);
    expect(words(1, 1, { checkpoint: 'planned' })).toEqual(['You know the idea of this chapter.', 'The checkpoint that completes the cat is still being written.']);
  });
  it('is glad when it is complete', () => {
    expect(words(8, 8, { whole: true, checkpoint: 'ready' })).toEqual(['You know all 8 ideas.', 'The cat is complete.']);
  });
  it('says so when nothing can be learned yet', () => {
    expect(words(0, 5, { ready: 0, checkpoint: 'planned' })).toEqual(['5 ideas to learn.', 'The lessons are still being written.']);
  });
});

describe('what the map says about a lesson', () => {
  const learned = (seen: number, last?: number) => ({ ...emptyState(), lessons: { 'qm/cat': { started: 0, at: 0, steps: {}, done: seen, seen } }, cards: { 'qm/cat#what': { concept: 'c', due: now + 3 * DAY, ...(last ? { last } : {}) } } });

  it('invites, and never locks anything', () => {
    expect(stateWords(emptyState(), 'qm/cat', 'ready', now)).toBe('Ready when you are');
    expect(stateWords(emptyState(), 'qm/cat', 'new', now)).toBe('Not started. You can still open it');
    expect(stateWords(emptyState(), 'qm/cat', 'later', now)).toBe('Not written yet');
    expect(stateWords(emptyState(), 'qm/cat', 'half', now)).toBe('You are half way through');
  });
  it('says when something known comes back, and since when something sinks', () => {
    expect(stateWords(learned(now), 'qm/cat', 'known', now)).toBe('You know this. It comes back in 3 days');
    expect(stateWords(learned(now - 9 * DAY), 'qm/cat', 'sinking', now)).toBe('Sinking. You last saw it 9 days ago');
    expect(stateWords(learned(now - 20 * DAY, now - 2 * DAY), 'qm/cat', 'sinking', now)).toBe('Sinking. You last saw it 2 days ago'); // in a review
    expect(stateWords(learned(now - DAY / 24), 'qm/cat', 'sinking', now)).toBe('Sinking. You last saw it today');
    expect(stateWords(learned(now), 'qm/cat', 'mastered', now)).toBe('You know this by heart');
  });
  it('has a button that fits', () => {
    expect((['ready', 'new', 'half', 'known', 'mastered', 'sinking', 'later'] as const).map(buttonWords)).toEqual(['Start', 'Start anyway', 'Go on', 'Do it again', 'Do it again', 'Do it again', '']);
  });
});

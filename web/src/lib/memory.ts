/**
 * When a question comes back. The model is FSRS-6 with its published settings:
 * a question returns on the day when the chance of still knowing it falls to 90%.
 * https://github.com/open-spaced-repetition/free-spaced-repetition-scheduler
 */
import { fsrs } from 'ts-fsrs';
import { addDays, dayOf, daysBetween, sayAway, startOf } from './day';

export const GRADES = ['forgot', 'hard', 'good', 'easy'] as const;
export type Grade = (typeof GRADES)[number];

export interface Memory {
  /** The moment from which it is asked again. */
  due: number;
  /** After this many days, the chance of still knowing it is 90%. Missing before the first review. */
  stability?: number;
  difficulty?: number;
  last?: number;
  reviews?: number;
  lapses?: number;
}

/** An idea that lasts this many days counts as mastered. */
export const MASTERED = 60;
const TEN_MINUTES = 600_000;

const model = fsrs({ enable_fuzz: false });

const wait = (at: number, days: number) => startOf(addDays(dayOf(at), days));

/** A question that was just learned. It comes for the first time tomorrow. */
export const fresh = (now: number): Memory => ({ due: wait(now, 1) });

export const isDue = (memory: Memory, now: number): boolean => memory.due <= now;

/** Just forgotten, and asked again after ten minutes. All others wait for the beginning of a day. */
const comesAgain = ({ last, due }: Memory): boolean => last !== undefined && due === last + TEN_MINUTES;

/** Days until it comes back, 0 for today. A forgotten question belongs to the evening on which it was forgotten, even if midnight comes before it does. */
export const daysUntil = (memory: Memory, now: number): number => (isDue(memory, now) || comesAgain(memory) ? 0 : Math.max(0, daysBetween(dayOf(now), dayOf(memory.due))));

export const isMastered = (memory: Memory): boolean => (memory.stability ?? 0) >= MASTERED;

const daysSince = (memory: Memory, now: number) => (memory.last === undefined ? 0 : Math.max(0, daysBetween(dayOf(memory.last), dayOf(now))));

/** The chance that somebody still knows it, from 0 to 1. */
export function knowing(memory: Memory, now: number): number {
  if (memory.stability === undefined || memory.last === undefined) return 1;
  return model.forgetting_curve(daysSince(memory, now), memory.stability);
}

export function rate(memory: Memory, grade: Grade, now: number): Memory {
  const before = memory.stability === undefined || memory.difficulty === undefined ? null : { stability: memory.stability, difficulty: memory.difficulty };
  const since = daysSince(memory, now);
  const next = model.next_state(before, since, GRADES.indexOf(grade) + 1);
  return {
    due: grade === 'forgot' ? now + TEN_MINUTES : wait(now, model.next_interval(next.stability, since)),
    stability: next.stability,
    difficulty: next.difficulty,
    last: now,
    reviews: (memory.reviews ?? 0) + 1,
    lapses: (memory.lapses ?? 0) + (grade === 'forgot' && before ? 1 : 0),
  };
}

/** What each of the four buttons would do. */
export function choices(memory: Memory, now: number): Record<Grade, { days: number; say: string }> {
  const offer = (grade: Grade) => {
    const days = daysUntil(rate(memory, grade, now), now);
    return { days, say: grade === 'forgot' ? '10 minutes' : sayAway(days) };
  };
  return { forgot: offer('forgot'), hard: offer('hard'), good: offer('good'), easy: offer('easy') };
}

/** How a lesson is played: one attempt at each exercise, and where somebody goes on. */
import type { Exercise, Step } from './content';
import { blank, check, keepRight, problem, type Draft, type Result } from './exercise';
import type { Kind, LessonRecord } from './state';

export interface Attempt {
  draft: Draft;
  /** What the last check said. It goes away as soon as the answer changes. */
  result: Result | null;
  /** Why something typed can't be checked yet. */
  note: string | null;
  /** How many hints are open. */
  hints: number;
  tries: number;
  /** The order in which the pieces lie. */
  seed: number;
}

export const attempt = (exercise: Exercise, seed: number): Attempt => ({ draft: blank(exercise), result: null, note: null, hints: 0, tries: 0, seed });

export const put = (now: Attempt, draft: Draft): Attempt => (now.result?.right ? now : { ...now, draft, result: null, note: null });

export function answerTo(exercise: Exercise, now: Attempt): Attempt {
  const note = problem(exercise, now.draft);
  if (note) return { ...now, note, result: null };
  return { ...now, note: null, result: check(exercise, now.draft), tries: now.tries + 1 };
}

/** The second try starts with everything that was right already. */
export const again = (exercise: Exercise, now: Attempt): Attempt => (now.result ? { ...now, draft: keepRight(exercise, now.draft, now.result), result: null } : now);

export const openHint = (exercise: Exercise, now: Attempt): Attempt => ({ ...now, hints: Math.min(exercise.hints?.length ?? 0, now.hints + 1) });

/** The name of the last screen in the address. */
export const DONE = 'done';

/** The number of the step to show. One more than the last one stands for the end. */
export function startAt(steps: { id: string }[], place: string, record: LessonRecord | undefined): number {
  if (place === DONE && record?.done !== undefined) return steps.length;
  const find = (id: string | undefined) => steps.findIndex((step) => step.id === id);
  return Math.max(0, find(place) >= 0 ? find(place) : find(record?.step));
}

/** "I already know this": every answer is right in the end, and only one of them needed a second try or a hint. */
export function knewIt(attempts: (Attempt | undefined)[]): boolean {
  const slips = attempts.filter((one) => one && (one.tries > 1 || one.hints > 0)).length;
  return slips <= 1 && attempts.every((one) => one?.result?.right);
}

/** What the bookmark of a step keeps. */
export function kindOf(step: Step): Kind {
  if (step.visual) return 'picture';
  if (step.exercise?.type === 'formula' || step.text.some((block) => block.type === 'formula')) return 'formula';
  return step.exercise ? 'question' : 'note';
}

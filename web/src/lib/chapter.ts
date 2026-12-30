/** The words on the map of a chapter. */
import { dayOf, daysBetween, sayAway, sayWhen } from './day';
import { cardsOf, daysLeft, type LessonState } from './learn';
import type { State } from './state';
import { capital, small } from './text';

interface Stone {
  known: number;
  total: number;
  /** How many of its lessons can be opened. */
  ready: number;
  whole: boolean;
  /** The state of its checkpoint, if it has one. */
  checkpoint?: string | undefined;
  /** “the cat” */
  called: string;
}

/** Two sentences that stand next to the animal: how far somebody is, and what comes next. */
export function animalWords({ known, total, ready, whole, checkpoint, called }: Stone): [string, string] {
  const left = total - known;
  const before = left === 0 ? (total === 1 ? 'You know the idea of this chapter.' : `You know all ${total} ideas.`) : known ? `You know ${known} of ${total} ideas.` : total === 1 ? 'One idea to learn.' : `${total} ideas to learn.`;
  if (whole) return [before, `${capital(called)} is complete.`];
  if (!ready) return [before, 'The lessons are still being written.'];
  if (!known) return [before, total === 1 ? `It polishes the whole ${called.replace(/^the /, '')}.` : `Each one polishes a part of ${called}.`];
  if (left) return [before, checkpoint ? `${capital(small(left))} more, and then the checkpoint completes ${called}.` : `${capital(small(left))} more and ${called} is complete.`];
  return [before, checkpoint === 'ready' ? `Now the checkpoint completes ${called}.` : `The checkpoint that completes ${called} is still being written.`];
}

export function stateWords(state: State, lesson: string, now: LessonState, at: number): string {
  switch (now) {
    case 'later':
      return 'Not written yet';
    case 'new':
      return 'Not started. You can still open it';
    case 'ready':
      return 'Ready when you are';
    case 'half':
      return 'You are half way through';
    case 'mastered':
      return 'You know this by heart';
    case 'known': {
      const days = daysLeft(state, lesson, at);
      return days === null ? 'You know this' : `You know this. It comes back ${sayWhen(days)}`;
    }
    case 'sinking': {
      const seen = Math.max(state.lessons[lesson]?.seen ?? 0, ...cardsOf(state, lesson).map((card) => card.last ?? 0));
      const days = daysBetween(dayOf(seen), dayOf(at));
      return `Sinking. You last saw it ${days < 1 ? 'today' : `${sayAway(days)} ago`}`;
    }
  }
}

const BUTTONS: Record<LessonState, string> = { later: '', new: 'Start anyway', ready: 'Start', half: 'Go on', known: 'Do it again', sinking: 'Do it again', mastered: 'Do it again' };
export const buttonWords = (now: LessonState): string => BUTTONS[now];

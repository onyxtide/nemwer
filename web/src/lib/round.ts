/** A round of reviews: which questions come, in which order, and what the page says about it. */
import { sayWhen } from './day';
import { coming, type Due } from './learn';
import { daysUntil } from './memory';
import type { State } from './state';
import { capital, list, small } from './text';

/** More than this many questions in one go would be too much of a good thing. */
export const MOST = 20;

/** One from each group in turn, until all groups are empty. */
function inTurn<T>(groups: T[][]): T[] {
  const longest = Math.max(0, ...groups.map((group) => group.length));
  return Array.from({ length: longest }, (_, n) => groups.flatMap((group) => group.slice(n, n + 1))).flat();
}

/** The questions that wait the longest. Two about the same idea only follow each other when nothing else is left. */
export function round(due: Due[], most = MOST): Due[] {
  const ideas = new Map<string, Due[]>();
  for (const card of due.slice(0, most)) ideas.set(card.lesson, [...(ideas.get(card.lesson) ?? []), card]);
  return inTurn([...ideas.values()]);
}

/** A minute of practice for two ideas that somebody takes for each other. The next questions about both come in turn. */
export function practice(state: State, ideas: [string, string], most = 6): Due[] {
  const all = coming(state);
  const groups = ideas.map((idea) => all.filter(({ key }) => state.cards[key]?.concept === idea));
  return groups.every((group) => group.length) ? inTurn(groups).slice(0, most) : [];
}

/** For every idea of a round, the share of its questions that are done. One that comes back today is not. */
export function progress(state: State, cards: Due[], now: number): Record<string, number> {
  const memories = new Map(coming(state).map(({ key, memory }) => [key, memory]));
  const done = ({ key }: Due) => daysUntil(memories.get(key) ?? { due: 0 }, now) > 0;
  return Object.fromEntries(
    [...new Set(cards.map(({ lesson }) => lesson))].map((id) => {
      const its = cards.filter(({ lesson }) => lesson === id);
      return [id, its.filter(done).length / its.length];
    }),
  );
}

export function skyWords(sinking: number, after: boolean): string {
  if (!sinking) return after ? 'Every sun is up again' : 'Every sun is up';
  return sinking === 1 ? 'One idea is sinking' : `${capital(small(sinking))} ideas are sinking`;
}

/** When the cards that somebody has just forgotten come again, on the same day. */
export function againWords(dues: number[], now: number): string {
  if (!dues.length) return '';
  const minutes = Math.ceil((Math.min(...dues) - now) / 60_000);
  const wait = minutes <= 1 ? 'a minute' : minutes < 90 ? `${minutes} minutes` : `${Math.round(minutes / 60)} hours`;
  return `${capital(small(dues.length))} ${dues.length === 1 ? 'card comes' : 'cards come'} back in ${wait}.`;
}

/** Which ideas come down next, and when. */
export function downWords(ideas: { title: string; days: number }[]): string {
  const up = ideas.filter(({ days }) => days > 0);
  const days = Math.min(...up.map((idea) => idea.days));
  const next = up.filter((idea) => idea.days === days).map(({ title }) => title);
  if (!next.length) return '';
  const names = next.length > 3 ? [...next.slice(0, 3), `${small(next.length - 3)} more`] : next;
  return `The next to touch the horizon ${next.length === 1 ? 'is' : 'are'} ${list(names)}, ${sayWhen(days)}.`;
}

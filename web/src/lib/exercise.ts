/** What somebody has put together so far, and what the marking says about it. The marking itself is shared with the checks. */
import { otherReplies, replies } from '../../../tools/player/replies.js';
import { mark } from '../../../tools/runtime/mark.js';
import { evaluate, names, parse } from '../../../tools/runtime/expr.js';
import type { Blocks, Exercise, Sort, Way } from './content';
import { tidy } from './formula';

/**
 * choice: the numbers of the picked options. predict: a way for each item. number, formula: what was typed.
 * fill: the number of the tile in each gap. order: the numbers of the items, as placed. sort: the number of the
 * group for each key. label: a name for each place. spot: the number of the line. explore: the controls.
 */
export type Draft = number[] | (Way | null)[] | string | (number | null)[] | Record<string, number> | (string | null)[] | number | null;

export interface Result {
  right: boolean;
  /** Pick many: nothing is wrong yet, but something is missing. */
  missing?: boolean;
  /** Which parts of the answer are right. */
  parts?: boolean[];
  /** What to read about the answer. When it is about one part of several, the name of that part comes first. */
  say: Blocks[];
  /** After the right answer: why the others are wrong. */
  others: Blocks[];
  /** What to read next to each item, in the order of the lesson. */
  items: Blocks[];
  /** Other ideas that a wrong answer belongs to. */
  mixes: string[];
}

export const sortItems = (exercise: Sort) => exercise.groups.flatMap((group, n) => group.items.map((item) => ({ ...item, group: n })));
const empty = (length: number) => Array.from({ length }, () => null);

export function blank(exercise: Exercise): Draft {
  switch (exercise.type) {
    case 'choice':
    case 'order':
      return [];
    case 'predict':
      return empty(exercise.items.length);
    case 'fill':
      return empty(exercise.gaps.length);
    case 'label':
      return empty(exercise.places.length);
    case 'sort':
      return {};
    case 'explore':
      return Object.fromEntries(exercise.controls.map((control) => [control.id, control.start]));
    case 'spot':
      return null;
    case 'number':
    case 'formula':
      return '';
  }
}

export function isReady(exercise: Exercise, draft: Draft): boolean {
  switch (exercise.type) {
    case 'choice':
      return (draft as number[]).length > 0;
    case 'order':
      return (draft as number[]).length === exercise.items.length;
    case 'sort':
      return Object.keys(draft as object).length === sortItems(exercise).length;
    case 'explore':
      return true;
    case 'number':
    case 'formula':
      return (draft as string).trim() !== '';
    case 'spot':
      return draft !== null;
    default:
      return (draft as unknown[]).every((part) => part !== null);
  }
}

/** A number as people write it: 36, 0,36, 1,234, −5, 3×10^8, 1/4, 36 %. */
export function readNumber(text: string, unit?: string): number | null {
  let words = text.trim().replace(/[−–]/g, '-').replace(/[×·]/g, '*');
  if (unit && words.toLowerCase().endsWith(unit.toLowerCase())) words = words.slice(0, -unit.length).trim();
  if (/^[-+]?[1-9]\d{0,2}([ \u00a0\u202f,]\d{3})+(\.\d+)?$/.test(words)) words = words.replace(/[ \u00a0\u202f,]/g, '');
  else words = words.replace(/^([-+]?\d*),(\d+)$/, '$1.$2');
  if (!words || /[a-z]/i.test(words.replace(/\d[eE][-+]?\d/g, ''))) return null;
  try {
    const value = evaluate(parse(words));
    return typeof value === 'number' ? value : null;
  } catch {
    return null;
  }
}

/** Why something typed can't be marked yet. That is no wrong answer. */
export function problem(exercise: Exercise, draft: Draft): string | null {
  if (exercise.type === 'number') return readNumber(draft as string, exercise.unit) === null ? 'Type a number, such as 12 or 0.5.' : null;
  if (exercise.type !== 'formula') return null;
  const symbols = Object.keys(exercise.symbols);
  try {
    const strange = [...names(parse(tidy(draft as string, symbols)))].find((name) => !symbols.includes(name));
    return strange === undefined ? null : `“${strange}” has no meaning here. Use ${symbols.join(', ')} and numbers.`;
  } catch {
    return 'This formula is not finished yet. Check the brackets and signs.';
  }
}

export function answerOf(exercise: Exercise, draft: Draft): unknown {
  switch (exercise.type) {
    case 'number':
      return readNumber(draft as string, exercise.unit);
    case 'formula':
      return tidy(draft as string, Object.keys(exercise.symbols));
    case 'fill':
      return (draft as (number | null)[]).map((tile) => (tile === null ? null : exercise.tiles[tile]));
    case 'sort': {
      const placed = draft as Record<string, number>;
      return exercise.groups.map((_, group) =>
        sortItems(exercise)
          .filter((item) => placed[item.key] === group)
          .map((item) => item.key),
      );
    }
    default:
      return draft;
  }
}

export function check(exercise: Exercise, draft: Draft): Result {
  const answer = answerOf(exercise, draft);
  const found = mark(exercise, answer);
  const { right, parts, missing, mixes_up } = found;
  const texts: Blocks[] = replies(exercise, answer, found);
  const each = exercise.type === 'predict' || exercise.type === 'sort';
  return { right, missing, parts, say: each ? [] : texts, items: each ? texts : [], others: right ? otherReplies(exercise, answer) : [], mixes: mixes_up };
}

/** After "Not quite" the pieces that are right stay, and the others go back. */
export function keepRight(exercise: Exercise, draft: Draft, result: Result): Draft {
  const right = (n: number) => result.parts?.[n] === true;
  switch (exercise.type) {
    case 'choice':
      return result.missing ? draft : [];
    case 'spot':
      return null;
    case 'order': {
      const slip = (draft as number[]).findIndex((_, n) => !right(n));
      return slip < 0 ? draft : (draft as number[]).slice(0, slip);
    }
    case 'sort': {
      const kept = sortItems(exercise).filter((_, n) => right(n));
      return Object.fromEntries(kept.map((item) => [item.key, item.group]));
    }
    case 'predict':
    case 'fill':
    case 'label':
      return (draft as (string | null)[]).map((part, n) => (right(n) ? part : null));
    default:
      return draft;
  }
}

function shuffle(size: number, seed: number): number[] {
  let state = (seed + 1) * 2654435761;
  const dice = () => {
    state = (state + 0x6d2b79f5) | 0;
    let t = Math.imul(state ^ (state >>> 15), 1 | state);
    t = (t + Math.imul(t ^ (t >>> 7), 61 | t)) ^ t;
    return ((t ^ (t >>> 14)) >>> 0) / 2 ** 32;
  };
  const order = Array.from({ length: size }, (_, n) => n);
  for (let n = size - 1; n > 0; n--) {
    const other = Math.floor(dice() * (n + 1));
    [order[n], order[other]] = [order[other]!, order[n]!];
  }
  return order;
}

/** The order in which the pieces are shown. A seed gives the same one again. */
export function mixed(exercise: Exercise, seed: number): number[] {
  const straight = (size: number) => Array.from({ length: size }, (_, n) => n);
  switch (exercise.type) {
    case 'choice':
      return exercise.keep_order ? straight(exercise.options.length) : shuffle(exercise.options.length, seed);
    case 'fill':
      return shuffle(exercise.tiles?.length ?? 0, seed);
    case 'sort':
      return shuffle(sortItems(exercise).length, seed);
    case 'label':
      return shuffle(exercise.places.length + (exercise.extra?.length ?? 0), seed);
    case 'order': {
      const order = shuffle(exercise.items.length, seed);
      const solved = order.length > 1 && order.every((item, n) => item === n);
      return solved ? [...order.slice(1), order[0]!] : order;
    }
    default:
      return [];
  }
}

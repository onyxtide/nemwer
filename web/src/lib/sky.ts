/** The sky of the reviews: each idea is a sun, and stands the higher, the later it comes back. */
import { coming } from './learn';
import { daysUntil, isDue } from './memory';
import type { State } from './state';

export interface Idea {
  /** The lesson that taught it. */
  id: string;
  /** Until its first question comes back. */
  days: number;
  /** Questions that can be answered now. */
  waits: number;
}

/** All ideas with something to come back. The one that comes first stands first. */
export function skyOf(state: State, now: number): Idea[] {
  const ideas = new Map<string, Idea>();
  for (const { lesson, memory } of coming(state)) {
    const waits = isDue(memory, now) ? 1 : 0;
    const days = daysUntil(memory, now);
    const idea = ideas.get(lesson);
    if (idea) Object.assign(idea, { days: Math.min(idea.days, days), waits: idea.waits + waits });
    else ideas.set(lesson, { id: lesson, days, waits });
  }
  return [...ideas.values()];
}

/** The highest place, for everything from two months on. */
export const TOP = 6;
/** How high a sun stands. Each step up doubles the time. */
export const climb = (days: number): number => Math.min(TOP, Math.log2(1 + days));

/** How far the horizon has fallen at some distance from its middle. */
export const sagOf = (distance: number, half: number, drop: number): number => drop * (1 - Math.sqrt(Math.max(0, 1 - (distance / half) ** 2)));

/** The room that there is, in pixels. */
export interface Frame {
  width: number;
  /** The height of one step up. */
  unit: number;
  /** The space for one sun. */
  sun: number;
  /** The width that stays free for one that is on the horizon. */
  column: number;
  /** The space for a name below its sun, or null for suns without names. */
  name: ((id: string) => { width: number; height: number }) | null;
  /** The suns on the horizon will rise while somebody looks, so nothing may stand in their way. */
  rises: boolean;
  /** The lines in the sky, in days, and the space for the words at the left end of each. */
  lines: number[];
  label: { width: number; height: number };
}
export interface Spot {
  /** The middle of the sun, as a share of the width. */
  x: number;
  named: boolean;
}

interface Box {
  left: number;
  right: number;
  top: number;
  bottom: number;
}
/** The space between two boxes, or -1 when they touch. */
function between(one: Box, other: Box): number {
  const across = Math.max(one.left - other.right, other.left - one.right);
  const down = Math.max(one.top - other.bottom, other.top - one.bottom);
  if (across < 0 && down < 0) return -1;
  return Math.hypot(Math.max(0, across), Math.max(0, down));
}

const MOST = 40;
const STEP = 8;
/** Beyond this distance, one place is as good as another. */
const FAR = 60;
const GOLDEN = 0.618034;

/** A number from 0 to 1 that is always the same for a name. */
function chance(name: string): number {
  let sum = 2166136261;
  for (const letter of name) sum = Math.imul(sum ^ letter.charCodeAt(0), 16777619);
  return (sum >>> 0) / 2 ** 32;
}

/** Finds a place for every sun, so that no two suns or names lie on each other. `down` are the ones on the horizon. */
export function arrange(down: string[], ideas: Idea[], { width, unit, sun, column, name, rises, lines, label }: Frame): { spots: Map<string, Spot>; left: number } {
  const spots = new Map<string, Spot>();
  const taken: Box[] = lines.map((days) => ({ left: 0, right: label.width, top: -unit * climb(days) - label.height, bottom: -unit * climb(days) }));

  const columns = name ? Math.floor(width / column) : 0;
  const named = name !== null && down.length <= columns;
  const low = down.slice(0, Math.floor(width / sun));
  for (const [n, id] of low.entries()) {
    const even = (n + 0.5) / low.length;
    const x = named ? (Math.round(even * columns - 0.5) + 0.5) / columns : even; // whole columns stay free for others
    const half = (named ? column : sun) / 2;
    spots.set(id, { x, named });
    taken.push({ left: x * width - half, right: x * width + half, top: rises ? -Infinity : -sun / 2, bottom: Infinity });
  }

  const find = (id: string, middle: number, size: { width: number; height: number } | null): boolean => {
    const wide = Math.max(sun, size?.width ?? 0);
    let best = { gap: -1, rank: 0, box: null as Box | null };
    const start = chance(id);
    for (let left = 0, n = 0; left + wide <= width; left += STEP, n++) {
      const box = { left, right: left + wide, top: middle - sun / 2, bottom: middle + sun / 2 + (size?.height ?? 0) };
      const gap = Math.min(FAR, ...taken.map((other) => between(box, other)));
      const rank = (start + n * GOLDEN) % 1; // so that the sky looks like a sky and not like a list
      if (gap > best.gap || (gap === best.gap && best.box && rank > best.rank)) best = { gap, rank, box };
    }
    if (!best.box) return false;
    taken.push(best.box);
    spots.set(id, { x: (best.box.left + best.box.right) / 2 / width, named: size !== null });
    return true;
  };
  for (const { id, days } of ideas.slice(0, MOST)) {
    const middle = -unit * climb(days);
    if (!name || !find(id, middle, name(id))) find(id, middle, null);
  }
  return { spots, left: down.length + ideas.length - spots.size };
}

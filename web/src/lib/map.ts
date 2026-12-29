/** Places the lessons of a chapter in rows: each one below everything that it builds on, and the checkpoint below them all. */
import type { MapLesson } from './content';

export interface Node {
  id: string;
  title: string;
  row: number;
  /** From 0 at the left to 1 at the right. */
  x: number;
}
export interface Line {
  from: string;
  to: string;
  /** Where the line crosses the rows in between, so that it doesn't run through a lesson. */
  past: { row: number; x: number }[];
}

type Card = Pick<MapLesson, 'id' | 'short' | 'builds_on'>;

const WIDTH = 3;
/** The places in a row of one, two or three lessons, and the gaps beside them. */
const PLACES: Record<number, number[]> = { 1: [0.5], 2: [0.287, 0.713], 3: [0.169, 0.5, 0.831] };
const GAPS: Record<number, number[]> = { 1: [0.17, 0.83], 2: [0.06, 0.5, 0.94], 3: [0.3345, 0.6655] };

const nearest = (all: number[], wanted: number) => all.reduce((best, x) => (Math.abs(x - wanted) < Math.abs(best - wanted) ? x : best));

export function layout(lessons: Card[], checkpoint?: Card): { nodes: Node[]; rows: Node[][]; lines: Line[] } {
  const here = new Set(lessons.map((lesson) => lesson.id));
  const before = new Map(lessons.map(({ id, builds_on }) => [id, builds_on.flatMap(({ lesson }) => (lesson && lesson !== id && here.has(lesson) ? [lesson] : []))]));

  const depths = new Map<string, number>();
  const depth = (id: string, path: string[] = []): number => {
    if (path.includes(id)) return 0; // a circle, which the checks of the maps don't let through
    const known = depths.get(id);
    if (known !== undefined) return known;
    const needs = before.get(id) ?? [];
    const found = needs.length ? 1 + Math.max(...needs.map((need) => depth(need, [...path, id]))) : 0;
    depths.set(id, found);
    return found;
  };

  const levels: Card[][] = [];
  for (const lesson of lessons) (levels[depth(lesson.id)] ??= []).push(lesson);

  const rows: Node[][] = [];
  const places = new Map<string, Node>();
  const put = (cards: Card[]) => {
    const row = cards.map(({ id, short }, n): Node => ({ id, title: short, row: rows.length, x: PLACES[cards.length]![n]! }));
    for (const node of row) places.set(node.id, node);
    rows.push(row);
  };
  for (const level of levels.filter(Boolean)) {
    // a lesson goes below the middle of what it builds on, so that few lines cross
    const middle = ({ id }: Card) => {
      const above = before.get(id)!.flatMap((need) => places.get(need)?.x ?? []);
      return above.length ? above.reduce((sum, x) => sum + x, 0) / above.length : 0.5;
    };
    const sorted = level
      .map((lesson, n) => ({ lesson, n, at: middle(lesson) }))
      .sort((a, b) => a.at - b.at || a.n - b.n)
      .map(({ lesson }) => lesson);
    const parts = Math.ceil(sorted.length / WIDTH);
    for (let n = 0, start = 0; n < parts; n++) {
      const size = Math.ceil((sorted.length - start) / (parts - n));
      put(sorted.slice(start, start + size));
      start += size;
    }
  }

  /** True when somebody who knows `id` has gone through `other` on the way. */
  const comesAfter = (id: string, other: string, seen = new Set<string>()): boolean => {
    if (seen.has(id)) return false;
    seen.add(id);
    return before.get(id)!.some((need) => need === other || comesAfter(need, other, seen));
  };
  const pairs = lessons.flatMap(({ id }) => {
    const needs = before.get(id)!;
    return needs.filter((from) => !needs.some((need) => need !== from && comesAfter(need, from))).map((from) => ({ from, to: id }));
  });
  if (checkpoint) {
    const ends = lessons.filter(({ id }) => !pairs.some(({ from }) => from === id));
    put([checkpoint]);
    pairs.push(...ends.map(({ id }) => ({ from: id, to: checkpoint.id })));
  }

  const lines = pairs.map(({ from, to }): Line => {
    const start = places.get(from)!;
    const end = places.get(to)!;
    const past: Line['past'] = [];
    for (let row = start.row + 1; row < end.row; row++) {
      const last = past.at(-1) ?? start;
      const straight = last.x + (end.x - last.x) / (end.row - row + 1);
      past.push({ row, x: nearest(GAPS[rows[row]!.length]!, straight) });
    }
    return { from, to, past };
  });
  return { nodes: rows.flat(), rows, lines };
}

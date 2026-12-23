import { describe, expect, it } from 'vitest';
import { layout } from '../../src/lib/map';
import type { MapLesson } from '../../src/lib/content';

/** `lesson('b', 'a')` builds on the lesson a. */
const lesson = (id: string, ...on: string[]) => ({ id, short: id, builds_on: on.map((other) => ({ title: other, lesson: other })) }) as unknown as MapLesson;
const rowsOf = (lessons: MapLesson[]) => layout(lessons).rows.map((row) => row.map((node) => node.title));
const pairs = (lessons: MapLesson[], checkpoint?: MapLesson) => layout(lessons, checkpoint).lines.map(({ from, to }) => `${from} ${to}`);

describe('the map', () => {
  it('puts a lesson below everything it builds on', () => {
    expect(rowsOf([lesson('c', 'b'), lesson('a'), lesson('b', 'a')])).toEqual([['a'], ['b'], ['c']]);
  });

  it('uses the longest way down', () => {
    expect(rowsOf([lesson('a'), lesson('b', 'a'), lesson('c', 'a', 'b')])).toEqual([['a'], ['b'], ['c']]);
  });

  it('never puts more than three side by side', () => {
    const rows = rowsOf(['a', 'b', 'c', 'd', 'e'].map((id) => lesson(id)));
    expect(Math.max(...rows.map((row) => row.length))).toBeLessThanOrEqual(3);
    expect(rows.flat()).toEqual(['a', 'b', 'c', 'd', 'e']);
  });

  it('keeps a lesson below its needs also when a row is split', () => {
    const { nodes } = layout([...['a', 'b', 'c', 'd'].map((id) => lesson(id)), lesson('e', 'd')]);
    const row = (id: string) => nodes.find((node) => node.title === id)!.row;
    expect(row('e')).toBeGreaterThan(row('d'));
  });

  it('draws a line for every need inside the chapter, and none for others', () => {
    expect(pairs([lesson('a'), lesson('b', 'a', 'elsewhere')])).toEqual(['a b']);
  });

  it('leaves out a line when a longer way says the same', () => {
    expect(pairs([lesson('a'), lesson('b', 'a'), lesson('c', 'b', 'a')])).toEqual(['a b', 'b c']);
  });

  it('leads a line that skips a row past the lessons there', () => {
    // a and x stand side by side, b below them, and c below b. The line from x to c passes b.
    const { lines } = layout([lesson('a'), lesson('x'), lesson('b', 'a'), lesson('c', 'b', 'x')]);
    expect(lines.map(({ from, to, past }) => [from, to, past])).toEqual([['a', 'b', []], ['b', 'c', []], ['x', 'c', [{ row: 1, x: 0.83 }]]]);
  });

  it('lays lines without crossings where it can', () => {
    // a feeds d and b feeds c, so c and d swap places
    expect(rowsOf([lesson('a'), lesson('b'), lesson('c', 'b'), lesson('d', 'a')])).toEqual([['a', 'b'], ['d', 'c']]);
  });

  it('survives lessons that need each other', () => {
    expect(rowsOf([lesson('a', 'b'), lesson('b', 'a')]).flat().sort()).toEqual(['a', 'b']);
  });

  it('spreads one, two and three lessons evenly', () => {
    const x = (n: number) => layout(Array.from({ length: n }, (_, i) => lesson(`l${i}`))).nodes.map((node) => node.x);
    expect(x(1)).toEqual([0.5]);
    expect(x(2)).toEqual([0.287, 0.713]);
    expect(x(3)).toEqual([0.169, 0.5, 0.831]);
  });

  it('puts the checkpoint below everything, after the lessons that lead to no other one', () => {
    const lessons = [lesson('a'), lesson('b', 'a'), lesson('c', 'a')];
    expect(layout(lessons, lesson('end')).rows.at(-1)).toEqual([{ id: 'end', title: 'end', row: 2, x: 0.5 }]);
    expect(pairs(lessons, lesson('end'))).toEqual(['a b', 'a c', 'b end', 'c end']);
  });
});

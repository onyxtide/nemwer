import { describe, expect, it } from 'vitest';
import { emptyState, type State } from '../../src/lib/state';
import { arrange, climb, sagOf, skyOf, type Frame, type Idea } from '../../src/lib/sky';

const DAY = 86_400_000;
const now = new Date('2026-12-23T18:30:00').getTime();
const wide: Frame = { width: 1160, unit: 61, sun: 30, column: 146, name: () => ({ width: 146, height: 45 }), rises: true, lines: [1, 7, 30], label: { width: 90, height: 24 } };
const phone: Frame = { width: 342, unit: 57, sun: 48, column: 48, name: null, rises: false, lines: [1, 7, 30], label: { width: 56, height: 22 } };

describe('the ideas in the sky', () => {
  const state: State = {
    ...emptyState(),
    cards: {
      'q/cat#one': { concept: 'q/a', due: now - DAY },
      'q/cat#two': { concept: 'q/a', due: now + 9 * DAY },
      'm/slopes#one': { concept: 'm/a', due: now + 3 * DAY },
      'm/slopes#two': { concept: 'm/a', due: now + DAY },
      'm/again#one': { concept: 'm/b', due: now + 600_000 },
    },
    kept: [
      { id: 'word:m/slopes:slope', kind: 'word', lesson: 'm/slopes', ref: 'slope', words: 'Slope', at: now, memory: { due: now - 5 } },
      { id: 'word:m/slopes:other', kind: 'word', lesson: 'm/slopes', ref: 'other', words: 'Other', at: now },
    ],
  };

  it('stand as high as the question that comes back first, whoever chose it', () => {
    expect(skyOf(state, now)).toEqual([
      { id: 'q/cat', days: 0, waits: 1 },
      { id: 'm/slopes', days: 0, waits: 1 },
      { id: 'm/again', days: 0, waits: 0 },
    ]);
    expect(skyOf({ ...state, kept: [] }, now).map(({ id, days }) => [id, days])).toEqual([['q/cat', 0], ['m/again', 0], ['m/slopes', 1]]);
  });

  it('are not up when one of their questions was just forgotten, shortly before midnight', () => {
    const late = new Date('2026-12-23T23:55:00').getTime();
    const cards = { 'q/cat#one': { concept: 'q/a', due: late + 300_000, last: late }, 'q/cat#two': { concept: 'q/a', due: late + 600_000, last: late } };
    expect(skyOf({ ...emptyState(), cards }, late)).toEqual([{ id: 'q/cat', days: 0, waits: 0 }]);
  });

  it('climb with the days, and not above the upper edge', () => {
    expect(climb(0)).toBe(0);
    expect(climb(1)).toBe(1);
    expect(climb(7)).toBe(3);
    expect(climb(9000)).toBe(climb(63));
  });
});

const boxes = (ideas: Idea[], down: string[], frame: Frame) => {
  const { spots } = arrange(down, ideas, frame);
  return ideas.flatMap(({ id, days }) => {
    const spot = spots.get(id);
    if (!spot) return [];
    const size = spot.named ? frame.name!(id) : { width: frame.sun, height: 0 };
    const half = size.width / 2;
    const middle = -frame.unit * climb(days);
    return [{ id, left: spot.x * frame.width - half, right: spot.x * frame.width + half, top: middle - frame.sun / 2, bottom: middle + frame.sun / 2 + size.height }];
  });
};
const crowd = (count: number): Idea[] => Array.from({ length: count }, (_, n) => ({ id: `s/idea-${n}`, days: 1 + ((n * 7) % 50), waits: 0 }));

describe('their places', () => {
  it.each([[1, [0.5]], [2, [0.25, 0.75]], [3, [1 / 6, 0.5, 5 / 6]]])('%d on the horizon stand side by side', (count, places) => {
    const down = crowd(count).map(({ id }) => id);
    const { spots } = arrange(down, [], phone);
    down.forEach((id, n) => expect(spots.get(id)!.x).toBeCloseTo(places[n]!));
  });

  it('leave whole columns free between them, so that the names of others fit in', () => {
    const down = ['x/one', 'x/two', 'x/three'];
    const others = [1, 1, 1, 4].map((days, n) => ({ id: `s/idea-${n}`, days, waits: 0 }));
    const { spots } = arrange(down, others, wide);
    expect(down.map((id) => spots.get(id)!.x)).toEqual([1.5 / 7, 3.5 / 7, 5.5 / 7]);
    expect([...spots.values()].filter(({ named }) => named).length).toBe(7);
    expect(new Set([...arrange(crowd(7).map(({ id }) => id), [], wide).spots.values()].map(({ x }) => x)).size).toBe(7);
  });

  it.each([['a computer', wide], ['a phone', phone]] as [string, Frame][])('keep away from the words of the lines on %s', (_, frame) => {
    for (const box of boxes(crowd(40), [], frame)) {
      for (const days of frame.lines) {
        const line = -frame.unit * climb(days);
        expect(box.left >= frame.label.width || box.bottom <= line - frame.label.height || box.top >= line, `${box.id} and the line of ${days}`).toBe(true);
      }
    }
  });

  it.each([['a computer', wide, 3], ['a phone', phone, 3], ['a full computer', wide, 40], ['a full phone', phone, 40]] as [string, Frame, number][])('never lie on top of each other on %s', (_, frame, count) => {
    const all = boxes(crowd(count), ['x/one', 'x/two'], frame);
    expect(all.length).toBeGreaterThan(2);
    for (const [n, one] of all.entries()) {
      expect(one.left).toBeGreaterThanOrEqual(-0.01);
      expect(one.right).toBeLessThanOrEqual(frame.width + 0.01);
      for (const other of all.slice(n + 1)) {
        const apart = one.right <= other.left + 0.01 || other.right <= one.left + 0.01 || one.bottom <= other.top + 0.01 || other.bottom <= one.top + 0.01;
        expect(apart, `${one.id} and ${other.id}`).toBe(true);
      }
    }
  });

  it('leave the way up free for a sun that is about to rise', () => {
    const down = ['x/one', 'x/two', 'x/three'];
    const { spots } = arrange(down, crowd(30), wide);
    for (const id of down) {
      const middle = spots.get(id)!.x * wide.width;
      for (const { left, right } of boxes(crowd(30), down, wide)) expect(right <= middle - 73 + 0.01 || left >= middle + 73 - 0.01).toBe(true);
    }
  });

  it('give a short name less room than a long one, so that more of them fit in', () => {
    const same = Array.from({ length: 12 }, (_, n) => ({ id: `s/idea-${n}`, days: 2, waits: 0 }));
    const named = (frame: Frame) => [...arrange([], same, frame).spots.values()].filter((spot) => spot.named).length;
    expect(named(wide)).toBeLessThan(8);
    expect(named({ ...wide, name: () => ({ width: 50, height: 20 }) })).toBe(12);
  });

  it('are the same each time', () => {
    expect([...arrange(['x/one'], crowd(12), wide).spots]).toEqual([...arrange(['x/one'], crowd(12), wide).spots]);
  });

  it('keep the names of the ideas that come first, and count the ones without a place', () => {
    const same = Array.from({ length: 60 }, (_, n) => ({ id: `s/idea-${n}`, days: 1, waits: 0 }));
    const { spots, left } = arrange([], same, wide);
    expect(spots.get('s/idea-0')!.named).toBe(true);
    expect([...spots.values()].some(({ named }) => !named)).toBe(true);
    expect(spots.size + left).toBe(60);
    expect(left).toBeGreaterThan(0);
  });

  it('give up the names on the horizon when there are too many of them', () => {
    const down = crowd(12).map(({ id }) => id);
    const { spots } = arrange(down, [], wide);
    expect(spots.size).toBe(12);
    expect([...spots.values()].every(({ named }) => !named)).toBe(true);
    expect(arrange(crowd(9).map(({ id }) => id), [], phone)).toMatchObject({ left: 2 });
  });
});

describe('the horizon', () => {
  it('is highest in the middle and falls to both sides', () => {
    expect(sagOf(0, 500, 34)).toBe(0);
    expect(sagOf(200, 500, 34)).toBeCloseTo(2.84, 1);
    expect(sagOf(-200, 500, 34)).toBe(sagOf(200, 500, 34));
    expect(sagOf(900, 500, 34)).toBe(34);
  });
});

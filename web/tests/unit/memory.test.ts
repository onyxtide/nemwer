import { describe, expect, it } from 'vitest';
import { dayOf, daysBetween } from '../../src/lib/day';
import { GRADES, choices, daysUntil, fresh, isDue, isMastered, knowing, rate, type Memory } from '../../src/lib/memory';

const DAY = 86_400_000;
const now = new Date('2026-12-23T18:30:00').getTime();
const away = (memory: Memory, from: number) => daysBetween(dayOf(from), dayOf(memory.due));

describe('memory', () => {
  it('asks for the first time on the next day', () => {
    const memory = fresh(now);
    expect(away(memory, now)).toBe(1);
    expect(isDue(memory, now)).toBe(false);
    // from the first minute of the day, not 24 hours later
    expect(isDue(memory, new Date('2026-12-24T00:00:01').getTime())).toBe(true);
  });

  it('offers ten minutes, a day, two days and eight days at the first review', () => {
    const offers = choices(fresh(now - DAY), now);
    expect(GRADES.map((grade) => offers[grade].say)).toEqual(['10 minutes', '1 day', '2 days', '8 days']);
  });

  it('keeps the promise that the buttons made', () => {
    const memory = fresh(now - DAY);
    for (const grade of ['hard', 'good', 'easy'] as const) {
      expect(away(rate(memory, grade, now), now)).toBe(choices(memory, now)[grade].days);
    }
  });

  it('brings a forgotten one back after ten minutes, on the same day', () => {
    const again = rate(fresh(now - DAY), 'forgot', now);
    expect(again.due).toBe(now + 600_000);
    expect(isDue(again, now + 600_000)).toBe(true);
  });

  it('counts a forgotten one as today, also when midnight comes before it does', () => {
    const late = new Date('2026-12-23T23:55:00').getTime();
    const memory = fresh(late - DAY);
    expect(daysUntil(rate(memory, 'forgot', now), now)).toBe(0);
    expect(daysUntil(rate(memory, 'forgot', late), late)).toBe(0);
    expect(choices(memory, late).forgot.days).toBe(0);
    // what somebody knew at that time is up until tomorrow, even if tomorrow is only five minutes away
    expect(daysUntil(rate(memory, 'hard', late), late)).toBe(1);
    expect(daysUntil(fresh(late), late)).toBe(1);
  });

  it('waits longer each time somebody still knows it', () => {
    let memory = fresh(now - DAY);
    let time = now;
    let last = 0;
    for (let n = 0; n < 5; n++) {
      memory = rate(memory, 'good', time);
      const days = away(memory, time);
      expect(days).toBeGreaterThan(last);
      last = days;
      time = memory.due + DAY / 2;
    }
    expect(last).toBeGreaterThan(300);
  });

  it('comes back sooner after a slip than before it', () => {
    let memory = rate(fresh(now - DAY), 'easy', now);
    const later = memory.due + 1;
    memory = rate(memory, 'forgot', later);
    memory = rate(memory, 'good', later + 600_000);
    expect(away(memory, later)).toBeLessThan(8);
    expect(memory.lapses).toBe(1);
  });

  it('knows how likely somebody still knows it', () => {
    const memory = rate(fresh(now - DAY), 'good', now);
    expect(knowing(memory, now)).toBeCloseTo(1, 5);
    expect(knowing(memory, now + 2 * DAY)).toBeCloseTo(0.9, 1);
    expect(knowing(memory, now + 90 * DAY)).toBeLessThan(0.6);
  });

  it('calls an idea mastered once it lasts for months', () => {
    let memory = fresh(now - DAY);
    let time = now;
    expect(isMastered(memory)).toBe(false);
    for (let n = 0; n < 3; n++) {
      memory = rate(memory, 'good', time);
      expect(isMastered(memory)).toBe(false);
      time = memory.due + DAY / 2;
    }
    expect(isMastered(rate(memory, 'good', time))).toBe(true);
  });
});

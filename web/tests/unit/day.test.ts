import { describe, expect, it } from 'vitest';
import { addDays, dayOf, daysBetween, monthOf, sayAway, sayWhen, startOf } from '../../src/lib/day';

const at = (text: string) => new Date(text).getTime();

describe('days', () => {
  it('names the local day of a moment', () => {
    expect(dayOf(at('2026-12-23T00:00:00'))).toBe('2026-12-23');
    expect(dayOf(at('2026-12-23T23:59:59'))).toBe('2026-12-23');
  });

  it('counts days across the end of a month and a leap day', () => {
    expect(addDays('2026-12-31', 1)).toBe('2027-01-01');
    expect(addDays('2028-02-28', 1)).toBe('2028-02-29');
    expect(addDays('2026-03-01', -1)).toBe('2026-02-28');
    expect(daysBetween('2026-12-23', '2027-01-02')).toBe(10);
    expect(daysBetween('2027-01-02', '2026-12-23')).toBe(-10);
  });

  it('is not thrown off by the hour that summer time adds or takes', () => {
    // in most of Europe the clocks change on 29 March and 25 October 2026
    expect(daysBetween('2026-03-28', '2026-03-30')).toBe(2);
    expect(daysBetween('2026-10-24', '2026-10-26')).toBe(2);
    expect(dayOf(startOf('2026-03-29'))).toBe('2026-03-29');
  });

  it('lays out a month with its weeks starting on Monday', () => {
    const month = monthOf('2026-12-23');
    expect(month.name).toBe('December');
    expect(month.blanks).toBe(1); // 1 December 2026 is a Tuesday
    expect(month.days).toHaveLength(31);
    expect(month.days[0]).toBe('2026-12-01');
    expect(month.days.at(-1)).toBe('2026-12-31');
  });

  it('says when something comes back', () => {
    expect(sayWhen(0)).toBe('today');
    expect(sayWhen(1)).toBe('tomorrow');
    expect(sayWhen(2)).toBe('in 2 days');
    expect(sayWhen(13)).toBe('in 13 days');
    expect(sayWhen(14)).toBe('in 2 weeks');
    expect(sayWhen(46)).toBe('in 7 weeks');
    expect(sayWhen(60)).toBe('in 2 months');
    expect(sayWhen(365)).toBe('in 12 months');
    expect(sayWhen(800)).toBe('in 2 years');
  });

  it('says how long something stays away', () => {
    expect(sayAway(1)).toBe('1 day');
    expect(sayAway(8)).toBe('8 days');
    expect(sayAway(21)).toBe('3 weeks');
  });
});

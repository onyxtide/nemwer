/** Days as people live them: from midnight to midnight, wherever they are. */

export type Day = string; // 2026-12-23

const two = (n: number) => String(n).padStart(2, '0');
const parts = (day: Day) => day.split('-').map(Number) as [number, number, number];
const write = (date: Date): Day => `${date.getFullYear()}-${two(date.getMonth() + 1)}-${two(date.getDate())}`;

export const dayOf = (at: number): Day => write(new Date(at));

/** The first moment of a day. */
export function startOf(day: Day): number {
  const [year, month, date] = parts(day);
  return new Date(year, month - 1, date).getTime();
}

export function addDays(day: Day, days: number): Day {
  const [year, month, date] = parts(day);
  return write(new Date(year, month - 1, date + days));
}

export function daysBetween(from: Day, to: Day): number {
  const count = (day: Day) => {
    const [year, month, date] = parts(day);
    return Date.UTC(year, month - 1, date) / 86_400_000; // UTC has no summer time
  };
  return count(to) - count(from);
}

const MONTHS = ['January', 'February', 'March', 'April', 'May', 'June', 'July', 'August', 'September', 'October', 'November', 'December'];

export interface Month {
  name: string;
  year: number;
  /** Empty places before the first day, in a week that starts on Monday. */
  blanks: number;
  days: Day[];
}

export function monthOf(day: Day): Month {
  const [year, month] = parts(day);
  const first = new Date(year, month - 1, 1);
  const length = new Date(year, month, 0).getDate();
  return {
    name: MONTHS[month - 1]!,
    year,
    blanks: (first.getDay() + 6) % 7,
    days: Array.from({ length }, (_, n) => `${year}-${two(month)}-${two(n + 1)}`),
  };
}

/** "14 January", and the year when it is another one. */
export function sayDate(day: Day, today: Day): string {
  const [year, month, date] = parts(day);
  const text = `${date} ${MONTHS[month - 1]}`;
  return year === parts(today)[0] ? text : `${text} ${year}`;
}

/** A number of days as a length: "8 days", "3 weeks", "2 months". */
export function sayAway(days: number): string {
  const [n, unit] =
    days < 14 ? [days, 'day'] : days < 60 ? [Math.round(days / 7), 'week'] : days < 720 ? [Math.round(days / 30.4), 'month'] : [Math.round(days / 365), 'year'];
  return `${n} ${unit}${n === 1 ? '' : 's'}`;
}

export function sayWhen(days: number): string {
  if (days <= 0) return 'today';
  return days === 1 ? 'tomorrow' : `in ${sayAway(days)}`;
}

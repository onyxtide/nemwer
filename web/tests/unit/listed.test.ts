import { describe, expect, it } from 'vitest';
import { head } from '../../src/pages/map';

const unit = (id: string, ...states: string[]) => ({ id, title: id, question: 'Why?', summary: 'So.', lessons: states.map((state) => ({ id: `physics/${id}`, state })) });
const page = (units: ReturnType<typeof unit>[], chapter?: string) => {
  const data = { subject: { id: 'physics', title: 'Physics', line: 'From motion to light.', units }, chapter: units.find((one) => one.id === chapter) ?? null };
  return head(data as unknown as Parameters<typeof head>[0], chapter ? { subject: 'physics', unit: chapter } : { subject: 'physics' });
};

describe('what search engines may show', () => {
  it('is a subject or a chapter in which somebody can start a lesson', () => {
    const units = [unit('light', 'planned', 'ready'), unit('heat', 'planned')];
    expect(page(units).listed).toBe(true);
    expect(page(units, 'light').listed).toBe(true);
  });

  it('is not one that has only a plan', () => {
    const units = [unit('light', 'planned', 'ready'), unit('heat', 'planned')];
    expect(page(units, 'heat').listed).toBe(false);
    expect(page([unit('heat', 'planned')]).listed).toBe(false);
    expect(page([]).listed).toBe(false);
  });
});

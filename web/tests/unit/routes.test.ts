import { describe, expect, it } from 'vitest';
import { match, to } from '../../src/lib/routes';

describe('addresses', () => {
  it('finds the page for an address', () => {
    expect(match('/')).toEqual({ name: 'home', params: {} });
    expect(match('/subjects')).toEqual({ name: 'subjects', params: {} });
    expect(match('/subjects/physics')).toEqual({ name: 'map', params: { subject: 'physics' } });
    expect(match('/subjects/physics/light')).toEqual({ name: 'map', params: { subject: 'physics', unit: 'light' } });
    expect(match('/learn/physics/light')).toEqual({ name: 'lesson', params: { subject: 'physics', lesson: 'light' } });
    expect(match('/learn/physics/light/sources')).toEqual({ name: 'lesson-sources', params: { subject: 'physics', lesson: 'light' } });
    expect(match('/profile/hints')).toEqual({ name: 'profile', params: { part: 'hints' } });
  });

  it('is not picky about a slash at the end', () => {
    expect(match('/subjects/')).toEqual({ name: 'subjects', params: {} });
  });

  it('sends everything else to the page for lost visitors', () => {
    expect(match('/subjects/physics/light/more').name).toBe('lost');
    expect(match('/profile/secrets').name).toBe('lost');
    expect(match('/subjects/Physics%2F..').name).toBe('lost');
    expect(match('/%E0%A4%A').name).toBe('lost');
  });

  it('writes the address of a page', () => {
    expect(to.map('physics')).toBe('/subjects/physics');
    expect(to.map('physics', 'light')).toBe('/subjects/physics/light');
    expect(to.lesson('physics/light')).toBe('/learn/physics/light');
    expect(to.lesson('physics/light', 'step-two')).toBe('/learn/physics/light#step-two');
    expect(to.sources('physics/light')).toBe('/learn/physics/light/sources');
  });
});

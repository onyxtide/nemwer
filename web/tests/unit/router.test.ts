import { describe, expect, it } from 'vitest';
import { directionBetween, routeDepth } from '../../src/app/router';
import { match } from '../../src/lib/routes';

describe('navigation view-transition direction', () => {
  it('drills forward along the learning hierarchy', () => {
    expect(directionBetween(match('/'), match('/subjects'))).toBe('forward');
    expect(directionBetween(match('/subjects'), match('/subjects/quantum-mechanics'))).toBe('forward');
    expect(directionBetween(match('/subjects/quantum-mechanics'), match('/learn/quantum-mechanics/the-cat-in-the-box'))).toBe('forward');
    expect(directionBetween(match('/learn/quantum-mechanics/the-cat-in-the-box'), match('/learn/quantum-mechanics/the-cat-in-the-box/sources'))).toBe('forward');
    expect(directionBetween(match('/profile'), match('/profile/saved'))).toBe('forward');
  });

  it('goes backward on popstate or climbing back up', () => {
    expect(directionBetween(match('/today'), match('/subjects'), true)).toBe('backward');
    expect(directionBetween(match('/learn/quantum-mechanics/the-cat-in-the-box/sources'), match('/learn/quantum-mechanics/the-cat-in-the-box'))).toBe('backward');
    expect(directionBetween(match('/subjects/quantum-mechanics'), match('/subjects'))).toBe('backward');
    expect(directionBetween(match('/profile/progress'), match('/profile'))).toBe('backward');
  });

  it('cross-fades between peer tabs and initial views', () => {
    expect(directionBetween(match('/today'), match('/subjects'))).toBe('fade');
    expect(directionBetween(match('/subjects'), match('/review'))).toBe('fade');
    expect(directionBetween(match('/review'), match('/profile'))).toBe('fade');
    expect(directionBetween(null, match('/today'))).toBe('fade');
    expect(routeDepth(match('/settings'))).toBe(2);
  });
});

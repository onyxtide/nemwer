import { describe, expect, it } from 'vitest';
import { count, list, plain, small, soFar, withUnit } from '../../src/lib/text';
import type { Blocks } from '../../src/lib/content';

describe('words', () => {
  it('writes small numbers as words', () => {
    expect(small(0)).toBe('no');
    expect(small(3)).toBe('three');
    expect(small(12)).toBe('twelve');
    expect(small(13)).toBe('13');
  });

  it('counts things', () => {
    expect(count(1, 'idea')).toBe('1 idea');
    expect(count(3, 'idea')).toBe('3 ideas');
    expect(count(2, 'step', 'steps')).toBe('2 steps');
    expect(count(1234, 'day')).toBe('1,234 days');
  });

  it('says how many subjects have lessons', () => {
    const subjects = (...ready: number[]) => ready.map((lessons) => ({ ready: lessons }));
    expect(soFar(subjects(5, 0, 1))).toBe('Two of 3 subjects have lessons so far. The others are being written.');
    expect(soFar(subjects(5, 0, 0))).toBe('One of 3 subjects has lessons so far. The others are being written.');
    expect(soFar(subjects(5, 1, 1))).toBe('');
  });

  it('puts a unit behind a number, with a space where one belongs', () => {
    expect(withUnit('36', '%')).toBe('36%');
    expect(withUnit('90', '°')).toBe('90°');
    expect(withUnit('5', 'm')).toBe('5\u00a0m');
    expect(withUnit('5', undefined)).toBe('5');
  });

  it('joins a list as a person would say it', () => {
    expect(list([])).toBe('');
    expect(list(['a'])).toBe('a');
    expect(list(['a', 'b'])).toBe('a and b');
    expect(list(['a', 'b', 'c'])).toBe('a, b and c');
  });
});

describe('plain', () => {
  it('reads formulas, terms and lists as words, and leaves the source numbers out', () => {
    const blocks: Blocks = [
      {
        type: 'paragraph',
        content: [
          { type: 'text', text: 'The chance is ' },
          { type: 'maths', tex: 'a^2', mathml: '<math/>', say: 'a squared' },
          { type: 'text', text: ', says ' },
          { type: 'strong', content: [{ type: 'term', text: 'the rule', term: 'born-rule' }] },
          { type: 'text', text: '.' },
          { type: 'cite', source: 1, evidence: 'x' },
        ],
      },
      { type: 'list', items: [[{ type: 'text', text: 'one' }], [{ type: 'text', text: 'two' }]] },
      { type: 'formula', tex: 'x', mathml: '<math/>', say: 'x' },
    ];
    expect(plain(blocks)).toBe('The chance is a squared, says the rule. one, two. x');
  });

  it('leaves a word for a gap', () => {
    expect(plain([{ type: 'paragraph', content: [{ type: 'text', text: 'A ' }, { type: 'gap', index: 0 }, { type: 'text', text: ' day' }] }])).toBe('A … day');
  });
});

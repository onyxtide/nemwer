import { describe, expect, it } from 'vitest';
import { search, type Entry } from '../../src/lib/search';

const entry = (title: string, more: Partial<Entry> = {}): Entry => ({
  kind: 'idea',
  id: `physics/${title.toLowerCase().replace(/\W+/g, '-')}`,
  title,
  subject: 'physics',
  words: '',
  ...more,
});

const shelf: Entry[] = [
  entry('Light and shadow'),
  entry('Refraction', { words: 'Light bends when it enters glass.' }),
  entry('Lighthouses'),
  entry('Schrödinger’s cat', { subject: 'quantum-mechanics', words: 'A thought experiment. superposition' }),
  entry('Physics', { kind: 'subject', id: 'physics' }),
];
const titles = (q: string) => search(shelf, q).map((found) => found.title);

describe('search', () => {
  it('finds nothing for nothing', () => {
    expect(titles('')).toEqual([]);
    expect(titles('   ')).toEqual([]);
    expect(titles('quark')).toEqual([]);
  });

  it('puts whole words in a title before the start of one, and both before the text', () => {
    expect(titles('light')).toEqual(['Light and shadow', 'Lighthouses', 'Refraction']);
  });

  it('does not care about capitals, accents or apostrophes', () => {
    expect(titles('schrodingers CAT')).toEqual(['Schrödinger’s cat']);
    expect(titles("Schrödinger's")).toEqual(['Schrödinger’s cat']);
  });

  it('wants every word', () => {
    expect(titles('light glass')).toEqual(['Refraction']);
    expect(titles('light cat')).toEqual([]);
  });

  it('puts a lesson that can be played before one that is not written yet, when both fit as well', () => {
    const both = [entry('Light in glass', { kind: 'lesson', ready: false }), entry('Light in water', { kind: 'lesson', ready: true }), entry('Glass', { kind: 'lesson', ready: true, words: 'It bends light.' })];
    expect(search(both, 'light').map((found) => found.title)).toEqual(['Light in water', 'Light in glass', 'Glass']);
  });

  it('puts a subject first when its name is typed', () => {
    expect(titles('phys')[0]).toBe('Physics');
  });
});

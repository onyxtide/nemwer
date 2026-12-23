import { describe, expect, it } from 'vitest';
import { byline, licence, published } from '../../src/lib/works';

describe('who made a work', () => {
  it('names up to three people, and counts the others', () => {
    expect(byline({ authors: ['Ann'] })).toBe('Ann');
    expect(byline({ authors: ['Ann', 'Ben'] })).toBe('Ann and Ben');
    expect(byline({ authors: ['Ann', 'Ben', 'Cem'] })).toBe('Ann, Ben and Cem');
    expect(byline({ authors: ['Ann', 'Ben', 'Cem', 'Dora', 'Eva'] })).toBe('Ann, Ben and 3 others');
    expect(byline({ authors: ['Ann', 'Ben', 'Cem', 'Dora', 'Eva'] }, true)).toBe('Ann, Ben, Cem, Dora and Eva');
  });
  it('says when the list goes on, and when somebody only edited it', () => {
    expect(byline({ authors: ['Ann'], et_al: true })).toBe('Ann and others');
    expect(byline({ editors: ['Ann', 'Ben'] })).toBe('Edited by Ann and Ben');
    expect(byline({ institution: 'A university' })).toBe('A university');
    expect(byline({})).toBe('');
  });
});

describe('where a work appeared', () => {
  it('writes a paper as people cite it', () => {
    expect(published({ journal: 'Nature', volume: '649', issue: '8098', pages: '866-870', year: 2026 })).toBe('Nature 649, 866–870 (2026)');
    expect(published({ journal: 'Nature', year: 2026 })).toBe('Nature (2026)');
  });
  it('writes a book or a course with its house', () => {
    expect(published({ authors: ['Ann'], institution: 'IBM Quantum', year: 2025 })).toBe('IBM Quantum, 2025');
    expect(published({ institution: 'A university', edition: '3rd edition', year: 2020 })).toBe('3rd edition, 2020'); // the house stands in the byline
    expect(published({ year: 2020 })).toBe('2020');
    expect(published({})).toBe('');
  });
});

describe('a licence', () => {
  it('has the name that people know, and a link to its text', () => {
    expect(licence('CC-BY-SA-4.0')).toEqual({ name: 'CC BY-SA 4.0', link: 'https://creativecommons.org/licenses/by-sa/4.0/', open: true });
    expect(licence('CC-BY-NC-3.0-IGO')).toEqual({ name: 'CC BY-NC 3.0 IGO', link: 'https://creativecommons.org/licenses/by-nc/3.0/igo/', open: true });
    expect(licence('CC0-1.0')).toEqual({ name: 'CC0 1.0', link: 'https://creativecommons.org/publicdomain/zero/1.0/', open: true });
    expect(licence('CC-BY')).toEqual({ name: 'CC BY', open: true });
    expect(licence('LicenseRef-public-domain')).toEqual({ name: 'Public domain', open: true });
  });
  it('says plainly when a work is not open', () => {
    expect(licence('LicenseRef-none-shown')).toEqual({ name: 'Not open, so we only cite it', open: false });
    expect(licence('LicenseRef-all-rights-reserved').open).toBe(false);
    expect(licence(undefined).open).toBe(false);
  });
});

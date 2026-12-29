/** Books, papers and courses in words: who made them, where they appeared, and what their licence allows. */
import type { Work } from './content';
import { list } from './text';

const MOST = 3;

export function byline(work: Pick<Work, 'authors' | 'et_al' | 'editors' | 'institution'>, everybody = false): string {
  const name = (people: string[]) => {
    if (work.et_al) return `${people.join(', ')} and others`;
    return everybody || people.length <= MOST ? list(people) : `${people.slice(0, MOST - 1).join(', ')} and ${people.length - MOST + 1} others`;
  };
  if (work.authors?.length) return name(work.authors);
  if (work.editors?.length) return `Edited by ${name(work.editors)}`;
  return work.institution ?? '';
}

export function published(work: Partial<Work>): string {
  const { journal, volume, pages, year } = work;
  if (journal) return `${[journal, volume].filter(Boolean).join(' ')}${pages ? `, ${pages.replace(/(\d)-(\d)/g, '$1–$2')}` : ''}${year ? ` (${year})` : ''}`;
  const house = work.authors?.length || work.editors?.length ? work.institution : undefined; // else it stands in the byline
  return [house, work.edition, year].filter(Boolean).join(', ');
}

const CLOSED: Record<string, string> = {
  'none-shown': 'Not open, so we only cite it',
  'all-rights-reserved': 'All rights reserved, so we only cite it',
  'arXiv-default': 'Free to read on arXiv, but not open. We only cite it',
  unclear: 'Not clear, so we only cite it',
  'own-terms': 'It has its own terms, so we only cite it',
};

export function licence(id: string | undefined): { name: string; link?: string; open: boolean } {
  const own = /^LicenseRef-(.+)$/.exec(id ?? 'LicenseRef-none-shown')?.[1];
  if (own === 'public-domain') return { name: 'Public domain', open: true };
  if (own) return { name: CLOSED[own] ?? CLOSED['none-shown']!, open: false };
  const [, kind, version, place] = /^CC-(BY[A-Z-]*?)(?:-(\d\.\d))?(?:-([A-Z]+))?$/.exec(id!) ?? [];
  if (kind) {
    const name = ['CC', kind, version, place].filter(Boolean).join(' ');
    return version ? { name, link: `https://creativecommons.org/licenses/${[kind, version, place].filter(Boolean).join('/').toLowerCase()}/`, open: true } : { name, open: true };
  }
  const zero = /^CC0-(\d\.\d)$/.exec(id!)?.[1];
  return zero ? { name: `CC0 ${zero}`, link: `https://creativecommons.org/publicdomain/zero/${zero}/`, open: true } : { name: id!, open: true };
}

/** PubMed Central full-text URL for a PMC identifier (e.g. PMC12823444). */
export function pmcUrl(pmc: string | undefined): string | undefined {
  const clean = pmc?.trim().toUpperCase();
  return clean && /^PMC\d+$/.test(clean) ? `https://pmc.ncbi.nlm.nih.gov/articles/${clean}/` : undefined;
}

/** Plain-text citation suitable for copying to the clipboard. */
export function formatCitation(work: Work): string {
  const who = byline(work, true);
  const where = published(work);
  const doi = work.doi?.trim().replace(/^https?:\/\/(?:dx\.)?doi\.org\//i, '').replace(/^doi:\s*/i, '');
  const identifier = doi ? `https://doi.org/${doi}` : work.link;
  const pmc = pmcUrl(work.pmc) ? ` (${work.pmc!.trim().toUpperCase()})` : '';
  return [who ? `${who}.` : '', `${work.title}.`, where ? `${where}.` : '', identifier ? `${identifier}${pmc}` : pmc.trim()].filter(Boolean).join(' ');
}

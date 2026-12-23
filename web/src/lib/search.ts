/** Search over subjects, chapters, lessons and ideas. */

export interface Entry {
  kind: 'subject' | 'chapter' | 'lesson' | 'idea';
  id: string;
  title: string;
  subject: string;
  /** The lesson that teaches an idea, or the chapter of a lesson. */
  within?: string;
  level?: string;
  ready?: boolean;
  /** Other names and a summary. */
  words?: string;
}

const tidy = (text: string) =>
  text
    .normalize('NFD')
    .replace(/[\u0300-\u036f'’]/g, '')
    .toLowerCase();
const split = (text: string) => tidy(text).split(/[^\p{L}\p{N}]+/u).filter(Boolean);

const KIND = { subject: 2, chapter: 0.5, lesson: 0.25, idea: 0 };

export function search(entries: Entry[], query: string, most = 30): Entry[] {
  const wanted = split(query);
  if (!wanted.length) return [];
  const found: { entry: Entry; score: number }[] = [];
  for (const entry of entries) {
    const title = split(entry.title);
    const words = split(entry.words ?? '');
    let score = KIND[entry.kind] + (entry.ready ? 1 : 0);
    const all = wanted.every((word) => {
      const points = title.includes(word) ? 4 : title.some((t) => t.startsWith(word)) ? 3 : words.includes(word) ? 1.5 : words.some((w) => w.startsWith(word)) ? 1 : 0;
      score += points;
      return points > 0;
    });
    if (all) found.push({ entry, score: score - title.length / 100 });
  }
  return found
    .sort((a, b) => b.score - a.score || a.entry.title.localeCompare(b.entry.title))
    .slice(0, most)
    .map(({ entry }) => entry);
}

import type { Unit } from '../lib/content';
import type { Chapter } from '../lib/learn';
import { polished } from '../lib/learn';

export type Named = Pick<Unit['animal'], 'name' | 'figure'>;
export type Now = Pick<Chapter, 'known' | 'total' | 'whole'>;

/** What there is to see, for those who don't see it. */
export function looksLike({ name, figure }: Named, now: Now): string {
  const parts = figure?.parts ?? 0;
  const done = polished(now, parts);
  if (now.whole) return `${name}, a finished figurine of blue glass and gold`;
  return done === 0 ? `${name}, still raw stone` : `${name}, ${done} of ${parts} parts polished`;
}

/** The animal of a chapter: raw stone, polished part by part until all of it shines like glass. All its pictures have the same frame. */
export function Animal({ animal, now, class: look = '' }: { animal: Named; now: Now; class?: string }) {
  const { figure } = animal;
  if (!figure) return null;
  return <img class={`animal ${look}`} src={`${figure.folder}/stage-${polished(now, figure.parts)}.webp`} alt={looksLike(animal, now)} width="400" height="500" />;
}

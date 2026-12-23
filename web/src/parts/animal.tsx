import type { Unit } from '../lib/content';
import type { Chapter } from '../lib/learn';
import { polished } from '../lib/learn';

export type Named = Pick<Unit['animal'], 'name' | 'figure'>;
type Now = Pick<Chapter, 'known' | 'total' | 'awake'>;

/** What there is to see, for those who don't see it. */
export function looksLike({ name, figure }: Named, { known, total, awake }: Now): string {
  const parts = figure?.parts ?? 0;
  const done = polished(known, total, parts);
  if (awake) return `${name}, awake`;
  return done === 0 ? `${name}, still raw stone` : done === parts ? `${name}, all of its stone polished` : `${name}, ${done} of ${parts} parts of its stone polished`;
}

/** The animal of a chapter: raw stone, polished part by part, and alive at the end. All its pictures have the same frame. */
export function Animal({ animal, now, class: look = '' }: { animal: Named; now: Now; class?: string }) {
  const { figure } = animal;
  if (!figure) return null;
  const file = now.awake ? 'alive-small' : `stage-${polished(now.known, now.total, figure.parts)}`;
  return <img class={`animal ${look}`} src={`${figure.folder}/${file}.webp`} alt={looksLike(animal, now)} width="400" height="500" />;
}

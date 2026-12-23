import type { Chapter } from '../lib/learn';
import { polished } from '../lib/learn';
import { ANIMALS } from './figures';

export const hasFigure = (model: string): boolean => model in ANIMALS;

/** The animal of a chapter: raw stone, polished part by part, and alive at the end. */
export function Animal({ model, name, known, total, awake, class: look = '' }: { model: string; name: string; class?: string } & Pick<Chapter, 'known' | 'total' | 'awake'>) {
  const figure = ANIMALS[model];
  if (!figure) return null;
  const parts = figure.stone.length - 1;
  const done = polished(known, total, parts);
  const words = awake ? `${name}, awake` : done === 0 ? `${name}, still raw stone` : done === parts ? `${name}, all of its stone polished` : `${name}, ${done} of ${parts} parts of its stone polished`;
  const shape = awake ? figure.shape.alive : figure.shape.stone;
  return <img class={`animal ${look}`} src={awake ? figure.alive : figure.stone[done]} alt={words} width={Math.round(940 * shape)} height="940" />;
}

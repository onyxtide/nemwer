import { useState } from 'preact/hooks';
import type { Label } from '../../lib/content';
import { mixed } from '../../lib/exercise';
import { Points } from '../points';
import { isOver, markOf, Said, type Props } from './common';

export function LabelParts({ exercise, now, put }: Props<Label>) {
  const placed = now.draft as (string | null)[];
  const [chosen, choose] = useState<number | null>(null);
  const names = [...exercise.places.map((place) => place.name), ...(exercise.extra ?? [])];
  const at = chosen ?? Math.max(0, placed.indexOf(null));
  const over = isOver(now);

  const name = (words: string) => {
    const next = placed.map((old, n) => (n === at ? words : old === words ? null : old)); // each name fits one place
    put(next);
    const open = [...next.keys()].find((n) => n > at && next[n] === null) ?? next.indexOf(null);
    choose(open < 0 ? at : open);
  };
  return (
    <>
      <Points
        picture={exercise.figure}
        parts={exercise.places.map((place) => place.part)}
        point={(n, style) => {
          const mark = markOf(now, n);
          return (
            <button type="button" class="point-button" style={style} aria-pressed={n === at} aria-label={`Point ${n + 1}, ${exercise.places[n]!.find}. ${placed[n] ?? 'No name yet'}`} data-mark={mark} onClick={() => choose(n)}>
              <span aria-hidden="true">{n + 1}</span>
            </button>
          );
        }}
      />
      <p class="point-words" aria-live="polite">
        <strong>Point {at + 1}</strong> {exercise.places[at]!.find}
      </p>
      <div class="tiles" role="group" aria-label={`Names for point ${at + 1}`}>
        {mixed(exercise, now.seed).map((n) => {
          const words = names[n]!;
          const place = placed.indexOf(words);
          const mark = place < 0 ? undefined : markOf(now, place);
          return (
            <button key={words} type="button" class="tile" aria-pressed={place === at} data-mark={mark} disabled={over} onClick={() => name(words)}>
              {words}
              {place >= 0 && (
                <span class="tile-place">
                  <span class="hidden">, point </span>
                  {place + 1}
                </span>
              )}
              <Said mark={mark} />
            </button>
          );
        })}
      </div>
    </>
  );
}

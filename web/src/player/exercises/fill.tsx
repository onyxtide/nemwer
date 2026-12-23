import { useState } from 'preact/hooks';
import type { Fill } from '../../lib/content';
import { mixed } from '../../lib/exercise';
import { Words } from '../../parts/words';
import { isOver, markOf, Said, type Props } from './common';

export function FillParts({ exercise, now, put }: Props<Fill>) {
  const placed = now.draft as (number | null)[];
  const [chosen, choose] = useState<number | null>(null);
  const goal = chosen !== null && placed[chosen] === null ? chosen : placed.indexOf(null);
  const over = isOver(now);

  const take = (gap: number) => {
    choose(gap);
    if (placed[gap] !== null) put(placed.map((tile, n) => (n === gap ? null : tile)));
  };
  const place = (tile: number) => {
    if (goal < 0) return;
    put(placed.map((old, n) => (n === goal ? tile : old)));
    choose(null);
  };
  return (
    <>
      <div class="sentence">
        <Words
          blocks={exercise.text}
          gap={(n) => {
            const tile = placed[n] ?? null;
            const mark = tile === null ? undefined : markOf(now, n);
            return (
              <button type="button" class="gap" data-mark={mark} data-full={tile !== null} data-goal={!over && n === goal} disabled={over} aria-label={tile === null ? `Gap ${n + 1}, empty` : undefined} onClick={() => take(n)}>
                {tile !== null && (
                  <>
                    {exercise.tiles[tile]}
                    <Said mark={mark} />
                    {!over && <span class="hidden">. Take it out of gap {n + 1}</span>}
                  </>
                )}
              </button>
            );
          }}
        />
      </div>
      {!over && (
        <div class="tiles" role="group" aria-label={`Words for gap ${goal + 1 || placed.length}`}>
          {mixed(exercise, now.seed).map((tile) => (
            <button key={tile} type="button" class="tile" disabled={placed.includes(tile) || goal < 0} data-used={placed.includes(tile)} onClick={() => place(tile)}>
              {exercise.tiles[tile]}
            </button>
          ))}
        </div>
      )}
    </>
  );
}

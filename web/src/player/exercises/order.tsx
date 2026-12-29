import type { Order } from '../../lib/content';
import { mixed } from '../../lib/exercise';
import { Inline } from '../../parts/words';
import { isOver, markOf, Said, type Props } from './common';

export function OrderParts({ exercise, now, put }: Props<Order>) {
  const placed = now.draft as number[];
  const left = mixed(exercise, now.seed).filter((item) => !placed.includes(item));
  const over = isOver(now);
  return (
    <>
      {exercise.ends && <p class="end">{exercise.ends.first}</p>}
      <ol class="slots">
        {exercise.items.map((_, n) => {
          const item = placed[n];
          const mark = item === undefined ? undefined : markOf(now, n);
          return (
            <li>
              <span class="slot-number" aria-hidden="true">
                {n + 1}
              </span>
              {item === undefined ? (
                <span class="slot">
                  <span class="hidden">empty</span>
                </span>
              ) : (
                <button type="button" class="tile" data-mark={mark} disabled={over} onClick={() => put(placed.filter((one) => one !== item))}>
                  <Inline blocks={exercise.items[item]!.text} />
                  <Said mark={mark} />
                  {!over && <span class="hidden">. Take it out again</span>}
                </button>
              )}
            </li>
          );
        })}
      </ol>
      {exercise.ends && <p class="end">{exercise.ends.last}</p>}
      {left.length > 0 && (
        <div class="tiles" role="group" aria-label={`Choose number ${placed.length + 1}`}>
          {left.map((item) => (
            <button key={item} type="button" class="tile" onClick={() => put([...placed, item])}>
              <Inline blocks={exercise.items[item]!.text} />
            </button>
          ))}
        </div>
      )}
    </>
  );
}

import { useId } from 'preact/hooks';
import type { Predict, Way } from '../../lib/content';
import { Icon } from '../../parts/icon';
import { Inline, Words } from '../../parts/words';
import { isOver, markOf, Said, type Props } from './common';

const WAYS: [Way, string][] = [
  ['up', 'goes up'],
  ['same', 'stays the same'],
  ['down', 'goes down'],
];

export function PredictParts({ exercise, now, put }: Props<Predict>) {
  const name = useId();
  const ways = now.draft as (Way | null)[];
  const pick = (n: number, way: Way) => put(ways.map((old, at) => (at === n ? way : old)));
  return (
    <>
      <div class="change">
        <Words blocks={exercise.change} />
      </div>
      <ul class="rows">
        {exercise.items.map((item, n) => {
          const mark = markOf(now, n);
          return (
            <li class="row">
              <div class="row-line" role="radiogroup" aria-labelledby={`${name}-${n}`}>
                <span class="row-words" id={`${name}-${n}`}>
                  <Inline blocks={item.text} />
                  <Said mark={mark} />
                </span>
                <span class="ways">
                  {WAYS.map(([way, words]) => (
                    <label key={way} class="arrow" data-mark={ways[n] === way ? mark : undefined} title={words}>
                      <input type="radio" name={`${name}-${n}`} checked={ways[n] === way} disabled={isOver(now)} onChange={() => pick(n, way)} />
                      <Icon name={way} size={22} />
                      <span class="hidden">{words}</span>
                    </label>
                  ))}
                </span>
              </div>
              {now.result && (now.result.right || mark === 'wrong') && (
                <p class="why">
                  <Inline blocks={now.result.items[n]!} links />
                </p>
              )}
            </li>
          );
        })}
      </ul>
    </>
  );
}

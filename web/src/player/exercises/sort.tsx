import type { Sort } from '../../lib/content';
import { mixed, sortItems } from '../../lib/exercise';
import { Inline } from '../../parts/words';
import { isOver, markOf, Said, type Props } from './common';

export function SortParts({ exercise, now, put }: Props<Sort>) {
  const items = sortItems(exercise);
  const placed = now.draft as Record<string, number>;
  const order = mixed(exercise, now.seed);
  const next = order.map((n) => items[n]!).find((item) => !(item.key in placed));
  const over = isOver(now);
  const takeOut = (key: string) => {
    const { [key]: _, ...rest } = placed;
    put(rest);
  };
  return (
    <>
      {next && (
        <>
          <div class="card" aria-live="polite">
            <p class="soft small">
              {Object.keys(placed).length + 1} of {items.length}
            </p>
            <p class="card-words">
              <Inline blocks={next.text} />
            </p>
          </div>
          <div class="groups" role="group" aria-label="Where does it belong?" style={{ '--n': exercise.groups.length }}>
            {exercise.groups.map((group, n) => (
              <button key={group.name} type="button" class="button group" onClick={() => put({ ...placed, [next.key]: n })}>
                {group.name}
              </button>
            ))}
          </div>
        </>
      )}
      <div class="sorted">
        {exercise.groups.map((group, n) => {
          const inside = order.filter((item) => placed[items[item]!.key] === n);
          if (!inside.length) return null;
          return (
            <section key={group.name}>
              <h3>{group.name}</h3>
              <ul>
                {inside.map((at) => {
                  const item = items[at]!;
                  const mark = markOf(now, at);
                  return (
                    <li key={item.key}>
                      <button type="button" class="tile" data-mark={mark} disabled={over} onClick={() => takeOut(item.key)}>
                        <Inline blocks={item.text} />
                        <Said mark={mark} />
                        {!over && <span class="hidden">. Take it out again</span>}
                      </button>
                      {now.result && (over || mark === 'wrong') && (
                        <p class="why">
                          <Inline blocks={now.result.items[at]!} links />
                        </p>
                      )}
                    </li>
                  );
                })}
              </ul>
            </section>
          );
        })}
      </div>
    </>
  );
}

import { useId } from 'preact/hooks';
import type { Choice } from '../../lib/content';
import { mixed } from '../../lib/exercise';
import { Inline } from '../../parts/words';
import { Drawing } from '../visual';
import { isOver, Ring, Said, type Mark, type Props } from './common';

export function ChoiceParts({ exercise, now, put }: Props<Choice>) {
  const name = useId();
  const picked = now.draft as number[];
  const many = exercise.pick === 'many';
  const pick = (n: number) => put(!many ? [n] : picked.includes(n) ? picked.filter((one) => one !== n) : [...picked, n]);
  return (
    <>
      {many && <p class="soft small">More than one of them fits.</p>}
      <div class={`options ${exercise.options.some((option) => option.picture) ? 'pictures' : ''}`} role={many ? 'group' : 'radiogroup'} aria-labelledby="question">
        {mixed(exercise, now.seed).map((n) => {
          const option = exercise.options[n]!;
          const on = picked.includes(n);
          const mark: Mark = on && now.result ? (option.correct ? 'right' : 'wrong') : undefined;
          return (
            <label key={n} class="option" data-mark={mark}>
              <input type={many ? 'checkbox' : 'radio'} name={name} checked={on} disabled={isOver(now)} onChange={() => pick(n)} />
              <Ring mark={mark} square={many} />
              <span class="option-words">
                {option.text && <Inline blocks={option.text} />}
                {option.picture && <Drawing picture={option.picture} />}
                <Said mark={mark} />
              </span>
            </label>
          );
        })}
      </div>
    </>
  );
}

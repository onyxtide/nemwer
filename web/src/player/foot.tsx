/** The lower edge of a step. One button there leads on. */
import type { ComponentChildren, Ref, RefObject } from 'preact';
import type { Exercise } from '../lib/content';
import { isReady } from '../lib/exercise';
import type { Attempt } from '../lib/play';
import { capital, small } from '../lib/text';
import { Words } from '../parts/words';

/** "Two of three are right", where every item has its own reason next to it. */
function summary(now: Attempt): string | null {
  const { right, parts, items } = now.result!;
  if (!items.length || !parts) return null;
  const good = parts.filter(Boolean).length;
  if (right) return 'All of them fit. Next to each one you can read why.';
  return `${capital(good ? small(good) : 'none')} of ${small(parts.length)} ${good === 1 ? 'is' : 'are'} right. The others say what to look at again.`;
}

interface Props {
  exercise: Exercise | undefined;
  now: Attempt | null;
  last: boolean;
  challenge: boolean;
  onHint(): void;
  onAgain(): void;
  onNext(): void;
  onBack: (() => void) | null;
  box: RefObject<any>;
  main: Ref<HTMLButtonElement>;
}

export function Foot({ exercise, now, last, challenge, onHint, onAgain, onNext, onBack, box, main }: Props) {
  const back = onBack && (
    <button type="button" class="button bare back" onClick={onBack}>
      Back
    </button>
  );

  if (!exercise || !now) {
    return (
      <div class="step-foot" ref={box}>
        <div class="wrap foot-row">
          {back}
          <button type="button" class="button wide main" ref={main} onClick={onNext}>
            {last ? 'Finish' : 'Continue'}
          </button>
        </div>
      </div>
    );
  }

  if (now.result) {
    const { right, missing, say, others } = now.result;
    const words = summary(now);
    const buttons: ComponentChildren = right ? (
      <button type="button" class="button wide main" ref={main} aria-describedby="answer" onClick={onNext}>
        {last ? 'Finish' : 'Continue'}
      </button>
    ) : (
      <>
        <button type="button" class="button main" ref={main} aria-describedby="answer" onClick={onAgain}>
          {missing ? 'Look again' : 'Try again'}
        </button>
        <button type="button" class="button ground" onClick={onNext}>
          {last ? 'Finish' : 'Move on'}
        </button>
      </>
    );
    return (
      <section class={`step-foot answer ${right ? 'right' : 'wrong'}`} ref={box} aria-label="Your answer">
        <div class="wrap foot-row">
          <div class="answer-words" id="answer">
            <p class="answer-title">{right ? 'Right' : missing ? 'Almost' : 'Not quite'}</p>
            {missing && <p>What you chose is right, and something is still missing.</p>}
            {words && <p>{words}</p>}
            {say.map((blocks) => (
              <Words blocks={blocks} />
            ))}
            {others.length > 0 && (
              <details class="others">
                <summary>Why not the others?</summary>
                <ul>
                  {others.map((blocks) => (
                    <li>
                      <Words blocks={blocks} />
                    </li>
                  ))}
                </ul>
              </details>
            )}
          </div>
          <div class="foot-buttons">{buttons}</div>
        </div>
      </section>
    );
  }

  const hints = exercise.hints ?? [];
  return (
    <div class="step-foot" ref={box}>
      <div class="wrap foot-row">
        {back}
        <div class="hints" role="status" tabIndex={-1}>
          {hints.slice(0, now.hints).map((hint) => (
            <Words blocks={hint} />
          ))}
        </div>
        <div class="foot-buttons">
          {challenge && (
            <button type="button" class="button bare" onClick={onNext}>
              {last ? 'Finish without it' : 'Skip it'}
            </button>
          )}
          {now.hints < hints.length && (
            <button type="button" class="button quiet" aria-keyshortcuts="h" title="Show a hint (H)" onClick={onHint}>
              {now.hints ? 'Another hint' : 'Hint'}
            </button>
          )}
          <button type="submit" form="exercise" class="button wide main" ref={main} disabled={!isReady(exercise, now.draft)}>
            Check
          </button>
        </div>
      </div>
    </div>
  );
}

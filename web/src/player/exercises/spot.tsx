import { useId } from 'preact/hooks';
import type { Spot } from '../../lib/content';
import { Inline } from '../../parts/words';
import { Points } from '../points';
import { isOver, Said, type Mark, type Props } from './common';

export function SpotParts({ exercise, now, put }: Props<Spot>) {
  const name = useId();
  const picked = now.draft as number | null;
  const mark: Mark = now.result ? (now.result.right ? 'right' : 'wrong') : undefined;
  if (exercise.figure && exercise.places) {
    const places = exercise.places;
    return (
      <>
        <Points
          picture={exercise.figure}
          parts={places.map((place) => place.part)}
          point={(n, style) => (
            <button type="button" class="point-button" style={style} aria-pressed={n === picked} aria-label={`Place ${n + 1}, ${places[n]!.find}`} data-mark={n === picked ? mark : undefined} disabled={isOver(now)} onClick={() => put(n)}>
              <span aria-hidden="true">{n + 1}</span>
            </button>
          )}
        />
        <p class="point-words" aria-live="polite">
          {picked === null ? (
            'Choose a number.'
          ) : (
            <>
              <strong>Place {picked + 1}</strong> {places[picked]!.find}
              <Said mark={mark} />
            </>
          )}
        </p>
      </>
    );
  }
  return (
    <div class="options lines" role="radiogroup" aria-labelledby="question">
      {(exercise.lines ?? []).map((line, n) => (
        <label key={n} class="option" data-mark={n === picked ? mark : undefined}>
          <input type="radio" name={name} checked={n === picked} disabled={isOver(now)} onChange={() => put(n)} />
          <span class="line-number" aria-hidden="true">
            {n + 1}
          </span>
          <span class="option-words">
            <Inline blocks={line.text} />
            {n === picked && <Said mark={mark} />}
          </span>
        </label>
      ))}
    </div>
  );
}

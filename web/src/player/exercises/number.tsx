import type { NumberAnswer } from '../../lib/content';
import { isOver, type Props } from './common';

export function NumberParts({ exercise, now, put }: Props<NumberAnswer>) {
  // the number keys of some phones have no minus
  const minus = [exercise.answer, ...(exercise.wrong ?? []).map((slip) => slip.answer ?? 0)].some((value) => value < 0);
  return (
    <div class="number">
      <input
        class="field"
        type="text"
        inputMode={minus ? 'text' : 'decimal'}
        autocomplete="off"
        enterkeyhint="done"
        aria-labelledby="question"
        aria-describedby={now.note ? 'note' : undefined}
        aria-invalid={now.note !== null || now.result?.right === false}
        data-mark={now.result ? (now.result.right ? 'right' : 'wrong') : undefined}
        value={now.draft as string}
        readOnly={isOver(now)}
        onInput={(event) => put(event.currentTarget.value)}
      />
      {exercise.unit && <span class="unit">{exercise.unit}</span>}
    </div>
  );
}

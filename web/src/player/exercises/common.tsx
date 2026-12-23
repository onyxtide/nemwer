import type { Exercise } from '../../lib/content';
import type { Draft } from '../../lib/exercise';
import type { Attempt } from '../../lib/play';
import { Icon } from '../../parts/icon';

export interface Props<E extends Exercise> {
  exercise: E;
  now: Attempt;
  put(draft: Draft): void;
}

export type Mark = 'right' | 'wrong' | undefined;

/** Said by a screen reader behind something that is marked with a colour and a sign. */
export const Said = ({ mark }: { mark: Mark }) => (mark ? <span class="hidden">{mark === 'right' ? ', right' : ', not quite'}</span> : null);

/** The circle in front of an answer: empty, chosen, right or wrong. */
export const Ring = ({ mark, square = false }: { mark: Mark; square?: boolean }) => (
  <span class={`ring ${square ? 'square' : ''}`} aria-hidden="true">
    {mark && <Icon name={mark === 'right' ? 'check' : 'close'} size={18} />}
  </span>
);

export const isOver = (now: Attempt): boolean => now.result?.right === true;
export const markOf = (now: Attempt, n: number): Mark => (now.result?.parts ? (now.result.parts[n] ? 'right' : 'wrong') : undefined);

/** Schrödinger's cat in its box. Three pictures take turns, and the figure in 3D does the same and can be turned around too. */
import { useEffect, useState } from 'preact/hooks';
import asleep from '../../../design/figures/box-asleep.webp';
import awake from '../../../design/figures/box-awake.webp';
import shut from '../../../design/figures/box-closed.webp';

import type { Model } from '../lib/content';
import { InTurn, type Move, Turnable } from './solid';

type State = 'awake' | 'shut' | 'asleep';
const PICTURES: Record<State, { file: string; alt: string }> = {
  awake: { file: awake, alt: 'The open box. A blue cat with a gold collar sits wide awake. Next to it stand a gold ball in front of a detector, a red hammer and a flask.' },
  shut: { file: shut, alt: 'The closed box, dark blue, with a golden sun on its front.' },
  asleep: { file: asleep, alt: 'The open box. The flask is broken, and the cat is fast asleep.' },
};
/** The moments of the animation "fall-asleep" (design/3d/figures/cat_in_box.py): awake, the lid just shut, still shut an hour later, asleep. */
const [AWAKE, SHUT, LATER, ASLEEP] = [0, 2.1, 3.5, 5.2];
const SHOWS: Record<State, Move> = { awake: [SHUT, AWAKE], shut: [AWAKE, SHUT], asleep: [LATER, ASLEEP] };
const NO_MODEL: Model = { type: 'model', model: 'schrodinger-cat' };

/**
 * Without an animation it starts open, and an hour in the shut box ends either way. "fall-asleep" is the hour in which an atom decayed.
 * On a page that many only pass by, `early` is off: then the figure is loaded once somebody has touched the box.
 */
export function Box({ animation, model = NO_MODEL, early = true }: { animation?: string; model?: Model; early?: boolean }) {
  const decays = animation === 'fall-asleep';
  const [state, turn] = useState<State>(decays ? 'shut' : 'awake');
  const [move, go] = useState<Move>(SHOWS[state]);
  const [touched, touch] = useState(false);
  const [all, load] = useState(false);
  useEffect(() => load(true), []); // the other two pictures come after the first, before somebody needs them

  const tap = () => {
    const next = state !== 'shut' ? 'shut' : decays || Math.random() < 0.5 ? 'asleep' : 'awake';
    touch(true);
    turn(next);
    go(state === 'asleep' ? [ASLEEP, LATER] : SHOWS[next]);
  };
  const pictures = (
    <div class="box">
      {(Object.keys(PICTURES) as State[]).map((name) => {
        const { file, alt } = PICTURES[name];
        return name === state || all ? <img key={name} class={`box-${name}`} src={file} alt={name === state ? alt : ''} data-on={name === state} width="1050" height="840" /> : null;
      })}
    </div>
  );
  return (
    <>
      <Turnable
        model={{ ...model, animation: 'fall-asleep', alt: PICTURES[state].alt }}
        move={move}
        early={early || touched}
        picture={pictures}
        actions={
          <button type="button" class="button quiet box-button" onClick={tap}>
            <InTurn all={['Shut the box for an hour', 'Open the box']} now={state !== 'shut' ? 'Shut the box for an hour' : 'Open the box'} />
          </button>
        }
      />
      <p class="hidden" aria-live="polite">
        {touched && PICTURES[state].alt}
      </p>
    </>
  );
}

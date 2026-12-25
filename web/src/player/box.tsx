/** Schrödinger's cat in its box. The three pictures take turns, and the figure itself can be turned around. */
import { useEffect, useState } from 'preact/hooks';
import asleep from '../../../design/figures/box-asleep.webp';
import awake from '../../../design/figures/box-awake.webp';
import shut from '../../../design/figures/box-closed.webp';

import type { Model } from '../lib/content';
import { Turnable } from './solid';

type State = 'awake' | 'shut' | 'asleep';
const PICTURES: Record<State, { file: string; alt: string }> = {
  awake: { file: awake, alt: 'The open box. A blue cat with a gold collar sits wide awake. Next to it stand a gold ball in front of a detector, a red hammer and a flask.' },
  shut: { file: shut, alt: 'The closed box, dark blue, with a golden sun on its front.' },
  asleep: { file: asleep, alt: 'The open box. The flask is broken, and the cat is fast asleep.' },
};
const NO_MODEL: Model = { type: 'model', model: 'schrodinger-cat' };

/** Without an animation it starts open, and an hour in the shut box ends either way. "fall-asleep" is the hour in which an atom decayed. */
export function Box({ animation, model = NO_MODEL }: { animation?: string; model?: Model }) {
  const decays = animation === 'fall-asleep';
  const [state, turn] = useState<State>(decays ? 'shut' : 'awake');
  const [touched, touch] = useState(false);
  const [all, load] = useState(false);
  useEffect(() => load(true), []); // the other two pictures come after the first, before somebody needs them

  const tap = () => {
    touch(true);
    turn(state !== 'shut' ? 'shut' : decays || Math.random() < 0.5 ? 'asleep' : 'awake');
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
        model={model}
        picture={pictures}
        actions={
          <button type="button" class="button quiet box-button" onClick={tap}>
            {state !== 'shut' ? 'Shut the box for an hour' : 'Open the box'}
          </button>
        }
      />
      <p class="hidden" aria-live="polite">
        {touched && PICTURES[state].alt}
      </p>
    </>
  );
}

/** Schrödinger's cat in its box. The three pictures take turns, as long as the figure itself is still being made. */
import { useEffect, useState } from 'preact/hooks';
import asleep from '../../../design/figures/box-asleep.webp';
import awake from '../../../design/figures/box-awake.webp';
import shut from '../../../design/figures/box-closed.webp';

type State = 'awake' | 'shut' | 'asleep';
const PICTURES: Record<State, { file: string; alt: string }> = {
  awake: { file: awake, alt: 'The open box. A blue cat with a gold collar sits wide awake. Next to it stand a gold ball in front of a detector, a red hammer and a flask.' },
  shut: { file: shut, alt: 'The closed box, dark blue, with a golden sun on its front.' },
  asleep: { file: asleep, alt: 'The open box. The flask is broken, and the cat is fast asleep.' },
};

/** Without an animation it starts open, and an hour in the shut box ends either way. "fall-asleep" is the hour in which an atom decayed. */
export function Box({ animation }: { animation?: string }) {
  const decays = animation === 'fall-asleep';
  const [state, turn] = useState<State>(decays ? 'shut' : 'awake');
  const [touched, touch] = useState(false);
  const [all, load] = useState(false);
  useEffect(() => load(true), []); // the other two pictures come after the first, before somebody needs them

  const tap = () => {
    touch(true);
    turn(state !== 'shut' ? 'shut' : decays || Math.random() < 0.5 ? 'asleep' : 'awake');
  };
  return (
    <>
      <div class="box">
        {(Object.keys(PICTURES) as State[]).map((name) => {
          const { file, alt } = PICTURES[name];
          return name === state || all ? <img key={name} class={`box-${name}`} src={file} alt={name === state ? alt : ''} data-on={name === state} width="1050" height="840" /> : null;
        })}
      </div>
      <button type="button" class="button quiet box-button" onClick={tap}>
        {state !== 'shut' ? 'Shut the box for an hour' : 'Open the box'}
      </button>
      <p class="hidden" aria-live="polite">
        {touched && PICTURES[state].alt}
      </p>
    </>
  );
}

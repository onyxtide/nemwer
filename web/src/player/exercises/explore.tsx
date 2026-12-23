import { evaluate, parse } from '../../../../tools/runtime/expr.js';
import { exploreValues } from '../../../../tools/runtime/mark.js';
import { show } from '../../../../tools/player/graph.js';
import type { Control, Explore } from '../../lib/content';
import { Curves } from '../visual';
import { isOver, type Props } from './common';

/** No space stands between a number and % or °, but one does before any other unit. */
export const withUnit = (value: string, unit: string | undefined): string => (unit ? `${value}${/^[%°]/.test(unit) ? '' : '\u00a0'}${unit}` : value);

export function ExploreParts({ exercise, now, put }: Props<Explore>) {
  const controls = now.draft as Record<string, number>;
  const known = exploreValues(exercise, controls) as Record<string, unknown>;
  const readouts = exercise.readouts.map((item) => ({
    label: item.label,
    value: withUnit(show(evaluate(parse(item.value), known), item.as), item.unit),
    colour: exercise.graph?.curves?.find((curve) => curve.label === item.label)?.colour,
  }));
  const heard = readouts.map((item) => `${item.label} ${item.value}`).join(', ');
  const slider = (control: Control) => {
    const value = controls[control.id]!;
    const words = withUnit(show(value), control.unit);
    return (
      <label key={control.id} class="slider">
        <span>{control.label}</span>
        <strong aria-hidden="true">{words}</strong>
        <input
          type="range"
          min={control.from}
          max={control.to}
          step={control.step}
          value={value}
          disabled={isOver(now)}
          aria-valuetext={heard ? `${words}. ${heard}` : words}
          style={{ '--at': (value - control.from) / (control.to - control.from) }}
          onInput={(event) => put({ ...controls, [control.id]: Number(event.currentTarget.value) })}
        />
      </label>
    );
  };
  return (
    <>
      {exercise.graph && <Curves plot={exercise.graph} known={known} />}
      <div class="sliders">{exercise.controls.map(slider)}</div>
      <dl class="readouts">
        {readouts.map(({ label, value, colour }) => (
          <div key={label}>
            <dt style={colour && { '--dot': `var(--nw-${colour})` }} class={colour ? 'dotted' : ''}>
              {label}
            </dt>
            <dd>{value}</dd>
          </div>
        ))}
      </dl>
    </>
  );
}

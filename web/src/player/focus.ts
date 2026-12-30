/**
 * A tile that somebody chooses goes to its place in the answer, or can't be used any more. If it had the focus, the
 * focus would be gone with it: nothing would show where you are, and a screen reader would say nothing. So the focus
 * goes on to the next tile, and after the last one to the button below.
 */
const CHOICES = '.tiles button, .groups button';

export interface Held {
  from: Element;
  at: number;
}

/** Before an answer changes: what has the focus, if it is in the exercise. */
export function holdFocus(exercise: Element): Held | null {
  const from = document.activeElement;
  if (!from || !exercise.contains(from)) return null;
  return { from, at: Math.max(0, [...exercise.querySelectorAll(CHOICES)].indexOf(from)) };
}

/** After it has changed. */
export function passFocus(held: Held | null, exercise: Element, below: HTMLElement | null) {
  if (!held || (held.from.isConnected && !(held.from as HTMLButtonElement).disabled)) return;
  const all = [...exercise.querySelectorAll<HTMLButtonElement>(CHOICES)];
  const next = [...all.slice(held.at), ...all.slice(0, held.at)].find((one) => !one.disabled);
  (next ?? below)?.focus({ preventScroll: true });
}

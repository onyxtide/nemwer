/** "Read lessons aloud" from the settings: a button that reads the step, with the voice of the device. */
import { useEffect, useState } from 'preact/hooks';
import { ready, settings } from '../app/store';
import type { Step } from '../lib/content';
import { plain } from '../lib/text';
import { Icon } from '../parts/icon';

/** What there is to hear in a step. A picture is described too. */
export function spoken(step: Step): string[] {
  const { visual, analogy, exercise } = step;
  return [
    `${step.title}.`,
    plain(step.text),
    visual && (visual.type === 'table' ? [visual.columns.join(', '), ...visual.rows.map((row) => row.map(plain).join(', '))].join('. ') : visual.alt),
    visual?.caption && plain(visual.caption),
    ...(analogy?.stands_for.map((row) => `${plain(row.here)} stands for ${plain(row.means)}.`) ?? []),
    analogy && `Where the picture stops working. ${plain(analogy.stops_working)}`,
    exercise && plain(exercise.ask),
    exercise?.type === 'predict' && plain(exercise.change),
  ].filter((words): words is string => Boolean(words));
}

export function Aloud({ step }: { step: Step }) {
  const [speaks, set] = useState(false);
  const stop = () => {
    speechSynthesis.cancel();
    set(false);
  };
  useEffect(() => () => void globalThis.speechSynthesis?.cancel(), []);
  if (!ready.value || !settings.value.aloud || !globalThis.speechSynthesis) return null;
  const start = () => {
    speechSynthesis.cancel();
    const parts = spoken(step).map((words) => Object.assign(new SpeechSynthesisUtterance(words), { lang: 'en' }));
    parts.at(-1)!.onend = () => set(false);
    parts.at(-1)!.onerror = () => set(false);
    parts.forEach((part) => speechSynthesis.speak(part));
    set(true);
  };
  return (
    <button type="button" class="round" aria-label={speaks ? 'Stop reading' : 'Read this step aloud'} title={speaks ? 'Stop reading' : 'Read aloud'} aria-pressed={speaks} onClick={speaks ? stop : start}>
      <Icon name={speaks ? 'close' : 'play'} />
    </button>
  );
}

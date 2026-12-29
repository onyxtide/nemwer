/** The sky with all ideas that somebody knows. Its suns stand the higher, the later they come back. */
import { useMemo, useRef } from 'preact/hooks';
import { sayWhen } from '../lib/day';
import { arrange, climb, sagOf, type Idea } from '../lib/sky';
import { small } from '../lib/text';
import { useMedia, useWidth } from '../parts/wide';

export interface Named {
  title: string;
  subject: string;
}

const LINES: [number, string][] = [
  [1, 'tomorrow'],
  [7, 'in a week'],
  [30, 'in a month'],
];
const lines = LINES.map(([days]) => days);
/** The curve of the ground in pixels, as the styles draw it. */
const DROP = 34;
const WIDE = { unit: 61, sun: 38, column: 146, rises: true, lines, label: { width: 80, height: 24 } };
const NARROW = { unit: 57.6, sun: 48, column: 48, name: null, rises: false, lines, label: { width: 58, height: 26 } };
/** On a phone with a short screen the button below should still be in sight. */
const SHORT = { ...NARROW, unit: 43 };

let pen: CanvasRenderingContext2D | null = null;
/** The space for a name, which has a line of 140 pixels at most. */
function sizeOf(name: string): { width: number; height: number } {
  pen ??= document.createElement('canvas').getContext('2d')!;
  pen.font = `500 15px ${getComputedStyle(document.body).fontFamily}`;
  const length = pen.measureText(name).width;
  const rows = Math.max(1, Math.ceil(length / 130));
  return { width: (rows === 1 ? length : 140) + 10, height: rows * 19 };
}

interface Props {
  ideas: Idea[];
  /** The same ideas when the round began. Their places stay as they were, whatever happens. */
  start: Idea[];
  /** How far the ideas of this round are lifted, from 0 to 1. */
  lifted: Record<string, number>;
  names: (id: string) => Named;
  /** The one that the page speaks about. */
  chosen: string | null;
  onChoose?: ((id: string) => void) | null;
  narrow: boolean;
}

export function Sky({ ideas, start, lifted, names, chosen, onChoose, narrow }: Props) {
  const box = useRef<HTMLDivElement>(null);
  const width = useWidth(box);
  const short = useMedia('(max-height: 719px)', false);
  const { spots, left } = useMemo(() => {
    const down = start.filter(({ days }) => days === 0).map(({ id }) => id);
    return arrange(width ? down : [], width ? start.filter(({ days }) => days > 0) : [], { width, ...(narrow ? (short ? SHORT : NARROW) : { ...WIDE, name: (id: string) => sizeOf(names(id).title) }) });
  }, [start, width, narrow, short, names]);

  const page = typeof window === 'undefined' ? 0 : document.documentElement.clientWidth;
  const half = narrow ? page / 2 + 70 : page * 0.54;

  const sun = ({ id, days }: Idea) => {
    const spot = spots.get(id);
    if (!spot) return null;
    const { title, subject } = names(id);
    const height = days ? climb(days) : (lifted[id] ?? 0) * 0.45;
    const low = height < 0.8;
    const style = { left: `${spot.x * 100}%`, '--climb': height, '--sag': low || narrow ? sagOf((spot.x - 0.5) * width, half, DROP) : 0 };
    const words = `${subject}, comes back ${sayWhen(days)}`;
    return (
      <li key={id} class="sky-sun" style={style} data-low={low} data-on={id === chosen}>
        {onChoose ? (
          <button type="button" aria-pressed={id === chosen} aria-label={`${title}, ${words}`} onClick={() => onChoose(id)}>
            <i />
          </button>
        ) : (
          <>
            <i />
            <span class={spot.named ? 'sky-name' : 'hidden'}>{title}</span>
            <span class="hidden">, {words}</span>
          </>
        )}
        {low && !height && <b aria-hidden="true" />}
      </li>
    );
  };

  return (
    <div ref={box} class="sky-field">
      {LINES.map(([days, words]) => (
        <p class="sky-line" style={{ '--climb': climb(days) }}>
          <span>{words}</span>
        </p>
      ))}
      <ul aria-label="The ideas that you know">{ideas.map(sun)}</ul>
      {left > 0 && width > 0 && <p class="sky-left">and {small(left)} more {left === 1 ? 'sun' : 'suns'}</p>}
    </div>
  );
}

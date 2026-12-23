/** The ideas of a chapter as suns, with a line from each one to those that build on it. What is known stands in the sky. */
import { useLayoutEffect, useMemo, useRef, useState } from 'preact/hooks';
import { clock, state } from '../app/store';
import type { ChapterMap, MapLesson } from '../lib/content';
import { sunsOf } from '../lib/content';
import { lessonState, type LessonState } from '../lib/learn';
import { layout, type Line, type Node } from '../lib/map';
import { Sun, SUN_WORDS } from './icon';

/** The height of the first row and of all others, in pixels. */
const FIRST = 74;
const ROW = 186;
/** Half the height of the signs. */
const HALF = { sun: 26, ready: 36, checkpoint: 30 };

const known = (now: LessonState) => ['known', 'sinking', 'mastered'].includes(now);

/** A curve that leaves one sun straight down and arrives straight down at the next. */
function curve(points: [x: number, y: number][]): string {
  return points
    .map(([x, y], n) => {
      const before = points[n - 1];
      if (!before) return `M${x} ${y}`;
      const middle = (before[1] + y) / 2;
      return `C${before[0]} ${middle} ${x} ${middle} ${x} ${y}`;
    })
    .join('');
}

const Horns = () => (
  <svg width="66" height="60" viewBox="0 0 64 58" aria-hidden="true" class="map-horns">
    <path d="M5.4 7.95C4.32 13.01 1.83 18.06 2.31 23.34 2.53 25.69 3.39 27.9 4.4 30 9 41.5 18.5 50.8 32 57 45.5 50.8 55 41.5 59.6 30 60.6 27.9 61.5 25.7 61.7 23.3 62.2 18.1 59.7 13 58.6 7.95 57.3 17.3 54 24.6 48 30 43.6 34 38.2 36 32 36S20.4 34 16 30C10 24.6 6.7 17.3 5.4 7.95Z" fill="currentColor" />
    <circle cx="32" cy="18" r="8.6" />
  </svg>
);

interface Props {
  chapter: ChapterMap;
  chosen: string | undefined;
  /** On a phone, a sun opens a sheet. On a wide screen it stands chosen, with its words beside the map. */
  wide: boolean;
  onChoose(lesson: MapLesson): void;
}

export function ChapterPicture({ chapter, chosen, wide, onChoose }: Props) {
  const lessons = useMemo(() => new Map(sunsOf(chapter).map((lesson) => [lesson.id, lesson])), [chapter]);
  const { nodes, rows, lines } = useMemo(() => layout(chapter.lessons, chapter.checkpoint), [chapter]);
  const stateOf = (id: string) => lessonState(state.value, lessons.get(id)!, clock.value);

  // the horizon runs through the first row with something that is still to be learned
  const horizon = rows.findIndex((row) => row.some((node) => !known(stateOf(node.id))));
  const middle = ({ row, x }: Node) => FIRST + row * ROW + (rows[row]!.length === 3 && x === 0.5 ? (horizon < 0 || row < horizon ? -22 : row > horizon ? 14 : -10) : 0);
  const height = FIRST + (rows.length - 1) * ROW + 132;

  // a line starts below the words of a sun, and only the browser knows how many lines those have
  const box = useRef<HTMLDivElement>(null);
  const [ends, setEnds] = useState<Record<string, number> | null>(null);
  useLayoutEffect(() => {
    const measure = () => {
      const all = [...box.current!.querySelectorAll<HTMLElement>('[data-lesson]')].map((sun) => [sun.dataset.lesson!, sun.offsetTop + sun.offsetHeight] as const);
      setEnds((old) => (old && all.every(([id, end]) => old[id] === end) ? old : Object.fromEntries(all)));
    };
    measure();
    const watch = new ResizeObserver(measure);
    watch.observe(box.current!);
    void document.fonts?.ready.then(measure);
    return () => watch.disconnect();
  }, [chapter, horizon]);

  const place = new Map(nodes.map((node) => [node.id, node]));
  const half = (id: string) => (id === chapter.checkpoint?.id ? HALF.checkpoint : stateOf(id) === 'ready' ? HALF.ready : HALF.sun);
  const path = ({ from, to, past }: Line) => {
    const start = place.get(from)!;
    const end = place.get(to)!;
    const between = past.flatMap(({ row, x }): [number, number][] => [[x * 100, FIRST + row * ROW - 40], [x * 100, FIRST + row * ROW + 84]]);
    return curve([[start.x * 100, ends![from]! + 8], ...between, [end.x * 100, middle(end) - half(to) - 10]]);
  };

  return (
    <div class="map" ref={box} style={{ height: `${height}px` }}>
      <div class="horizon" aria-hidden="true" style={{ top: `${horizon < 0 ? height - 14 : middle(rows[horizon]![0]!) + 20}px` }} />
      {ends && (
        <svg class="map-lines" viewBox={`0 0 100 ${height}`} preserveAspectRatio="none" aria-hidden="true">
          {lines.map((line) => (
            <path key={`${line.from} ${line.to}`} d={path(line)} vector-effect="non-scaling-stroke" />
          ))}
        </svg>
      )}
      {nodes.map((node) => {
        const now = stateOf(node.id);
        const lesson = lessons.get(node.id)!;
        const checkpoint = node.id === chapter.checkpoint?.id;
        return (
          <button
            key={node.id}
            type="button"
            class={`map-sun ${checkpoint ? 'map-checkpoint' : ''}`}
            data-lesson={node.id}
            data-state={now}
            style={{ left: `${node.x * 100}%`, top: `${middle(node) - half(node.id)}px` }}
            aria-pressed={wide ? node.id === chosen : undefined}
            aria-haspopup={wide ? undefined : 'dialog'}
            aria-label={`${checkpoint ? `Checkpoint: ${lesson.title}` : node.title}, ${SUN_WORDS[now]}`}
            onClick={() => onChoose(lesson)}
          >
            {checkpoint ? <Horns /> : now === 'ready' ? <span class="map-ring" /> : <Sun state={now} size={52} />}
            <span class="map-label">{checkpoint ? lesson.title : node.title}</span>
            {checkpoint && <span class="small soft">Checkpoint, wakes {chapter.animal.called}</span>}
          </button>
        );
      })}
    </div>
  );
}

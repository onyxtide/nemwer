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
    <path d="M5.4 7.95C4.32 13.01 1.83 18.06 2.31 23.34C2.53 25.69 3.39 27.91 4.46 30C8.68 38.26 16.61 44.19 25.38 46.94C27.47 47.59 29.79 48.2 32 48.2C34.21 48.2 36.53 47.59 38.62 46.94C47.39 44.19 55.32 38.26 59.54 30C60.63 27.88 61.5 25.61 61.7 23.22C62.13 17.98 59.68 12.97 58.6 7.95L57.4 8.05C57.26 12.42 58.34 18.25 56.91 22.32C55.83 25.39 53.65 28.17 51.31 30.38C40.45 40.63 22.26 40.3 11.85 29.55C9.89 27.53 8.08 25.07 7.12 22.39C5.65 18.32 6.75 12.43 6.6 8.05Z" fill="currentColor" />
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
            aria-label={checkpoint ? `${lesson.title}. Checkpoint, completes ${chapter.animal.called}, ${SUN_WORDS[now]}` : `${node.title}, ${SUN_WORDS[now]}`}
            onClick={() => onChoose(lesson)}
          >
            {checkpoint ? <Horns /> : now === 'ready' ? <span class="map-ring" /> : <Sun state={now} size={52} />}
            <span class="map-label">{checkpoint ? lesson.title : node.title}</span>
            {checkpoint && (
              <>
                {' '}
                <span class="small soft">Checkpoint, completes {chapter.animal.called}</span>
              </>
            )}
          </button>
        );
      })}
    </div>
  );
}

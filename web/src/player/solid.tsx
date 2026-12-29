/** A figure from the 3D library: first its picture, and the figure itself for those who want to turn it. */
import type { ComponentChildren } from 'preact';
import { useEffect, useRef, useState } from 'preact/hooks';
import room from '../../../design/3d/web/room.hdr?url';
import { howReady, solidFigure } from '../../../tools/player/solid.js';
import { settings } from '../app/store';
import type { Model } from '../lib/content';

type State = 'flat' | 'loading' | 'solid' | 'failed' | 'never';

const calm = () => settings.peek().still || matchMedia('(prefers-reduced-motion: reduce)').matches;
const library = () => import('@google/model-viewer');
/** Once the page has nothing else to do. Safari doesn't tell when that is. */
const later = (work: () => void) => ('requestIdleCallback' in window ? requestIdleCallback(work, { timeout: 4000 }) : setTimeout(work, 1200));

/** The words of a button that says different things in turn. All of them take up their place, so that the button never changes its size. */
export const InTurn = ({ all, now }: { all: string[]; now: string }) => (
  <span class="in-turn">
    {all.map((words) => (
      <span key={words} aria-hidden={words !== now}>
        {words}
      </span>
    ))}
  </span>
);

/** From one moment of an animation to another, in seconds. */
export type Move = readonly [from: number, to: number];

/** `picture` is what stands there first, and the figure takes its place. `actions` are buttons for both, and `move` is how the figure follows them. `early` loads it before anybody asks. */
export function Turnable({ model, picture, actions, move, early = true }: { model: Model; picture: ComponentChildren; actions?: ComponentChildren; move?: Move; early?: boolean }) {
  const [state, set] = useState<State>('flat');
  const [asked, ask] = useState(false);
  const place = useRef<HTMLDivElement>(null);
  const figure = useRef<ReturnType<typeof solidFigure> | null>(null);
  const { file, alt, view, animation } = model;

  useEffect(() => {
    if (!file || !place.current) return;
    const own = solidFigure({ place: place.current, file, alt: alt ?? '', room, view, animation, moment: move?.[1], still: calm(), library, change: (next: State) => set(next) });
    figure.current = own;
    return () => own.close();
  }, [file]);
  useEffect(() => {
    if (!file || !early) return;
    let open = true;
    later(() => open && void figure.current?.prepare(howReady(navigator)));
    return () => {
      open = false;
    };
  }, [file, early]);
  useEffect(() => move && figure.current?.move(...move), [move]);
  useEffect(() => figure.current?.describe(alt ?? ''), [alt]);

  const solid = state === 'solid';
  const tap = () => {
    ask(true);
    if (solid || state === 'loading') figure.current?.hide();
    else void figure.current?.show();
  };
  return (
    <>
      <div class="solid" data-state={state}>
        <div class="solid-picture" inert={solid} aria-hidden={solid}>
          {picture}
        </div>
        <div class="solid-figure" ref={place} aria-hidden={!solid} />
        <p class="solid-hint" aria-live="polite">
          {solid && 'Drag it to turn it'}
        </p>
      </div>
      <div class="box-actions">
        {actions}
        {file && state !== 'never' && (
          <button type="button" class="button quiet box-button" onClick={tap}>
            <InTurn all={['Turn it in 3D', 'One moment…', 'Show the picture']} now={solid ? 'Show the picture' : state === 'loading' ? 'One moment…' : 'Turn it in 3D'} />
          </button>
        )}
      </div>
      {state === 'failed' && <p role="alert">The figure could not be loaded. Please try again.</p>}
      {state === 'never' && asked && <p role="alert">This browser can’t show figures in 3D. The picture shows you the same.</p>}
    </>
  );
}

export function Solid({ model }: { model: Model }) {
  if (!model.poster) return null;
  return <Turnable model={model} picture={<img src={model.poster} alt={model.alt} width="1400" height="1120" />} />;
}

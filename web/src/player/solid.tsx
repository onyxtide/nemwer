/** A figure from the 3D library: first its picture, and the figure itself for those who want to turn it. */
import type { ComponentChildren } from 'preact';
import { useEffect, useRef, useState } from 'preact/hooks';
import room from '../../../design/3d/web/room.hdr?url';
import { howReady, solidFigure } from '../../../tools/player/solid.js';
import { settings } from '../app/store';
import type { Model } from '../lib/content';

type State = 'flat' | 'loading' | 'solid' | 'failed';

const calm = () => settings.peek().still || matchMedia('(prefers-reduced-motion: reduce)').matches;
const library = () => import('@google/model-viewer');
/** Once the page has nothing else to do. Safari doesn't tell when that is. */
const later = (work: () => void) => ('requestIdleCallback' in window ? requestIdleCallback(work, { timeout: 4000 }) : setTimeout(work, 1200));

/** `picture` is what stands there first. The figure takes its place, and `actions` are only for the picture. They keep their place, so that nothing on the page jumps. */
export function Turnable({ model, picture, actions }: { model: Model; picture: ComponentChildren; actions?: ComponentChildren }) {
  const [state, set] = useState<State>('flat');
  const place = useRef<HTMLDivElement>(null);
  const figure = useRef<ReturnType<typeof solidFigure> | null>(null);
  const { file, alt, view, animation } = model;

  useEffect(() => {
    if (!file || !place.current) return;
    const own = solidFigure({ place: place.current, file, alt: alt ?? '', room, view, animation, still: calm(), library, change: (next: State) => set(next) });
    figure.current = own;
    const much = howReady(navigator);
    let open = true;
    if (much !== 'nothing') {
      later(() => {
        if (!open) return;
        if (much === 'all') return void own.prepare();
        library().catch(() => {});
        fetch(file).catch(() => {});
      });
    }
    return () => {
      open = false;
      own.close();
    };
  }, [file]);

  const solid = state === 'solid';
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
        {actions && <span data-away={solid}>{actions}</span>}
        {file && (
          <button type="button" class="button quiet box-button" onClick={() => (solid || state === 'loading' ? figure.current?.hide() : figure.current?.show())}>
            {solid ? 'Show the picture' : state === 'loading' ? 'One moment…' : 'Turn it in 3D'}
          </button>
        )}
      </div>
      {state === 'failed' && <p role="alert">The figure could not be loaded. Please try again.</p>}
    </>
  );
}

export function Solid({ model }: { model: Model }) {
  if (!model.poster) return null;
  return <Turnable model={model} picture={<img src={model.poster} alt={model.alt} width="1400" height="1120" />} />;
}

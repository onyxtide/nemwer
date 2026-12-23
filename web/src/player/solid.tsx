/** A figure from the 3D library: first its picture, and the figure itself for those who want to turn it. */
import { useState } from 'preact/hooks';
import { settings } from '../app/store';
import type { Model } from '../lib/content';

const calm = () => settings.peek().still || matchMedia('(prefers-reduced-motion: reduce)').matches;

export function Solid({ model }: { model: Model }) {
  const [state, set] = useState<'flat' | 'loading' | 'solid' | 'failed'>('flat');
  const open = async () => {
    if (state === 'solid') return set('flat');
    set('loading');
    try {
      await import('@google/model-viewer');
      set('solid');
    } catch {
      set('failed');
    }
  };
  if (!model.poster) return null;
  return (
    <>
      <div class="solid">
        {state === 'solid' ? (
          <model-viewer
            src={model.file}
            poster={model.poster}
            alt={model.alt}
            camera-controls
            touch-action="pan-y"
            interaction-prompt="none"
            shadow-intensity="0.6"
            animation-name={model.animation}
            autoplay={model.animation && !calm() ? true : undefined}
          />
        ) : (
          <img src={model.poster} alt={model.alt} />
        )}
      </div>
      <button type="button" class="button quiet box-button" onClick={open} disabled={state === 'loading'}>
        {state === 'solid' ? 'Back to the picture' : 'Turn it around'}
      </button>
      {state === 'failed' && <p role="alert">The figure could not be loaded. Please try again.</p>}
    </>
  );
}

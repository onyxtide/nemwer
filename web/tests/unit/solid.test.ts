// @vitest-environment happy-dom
import { beforeEach, describe, expect, it, vi } from 'vitest';
import { howReady, solidFigure } from '../../../tools/player/solid.js';

const view = { orbit: [-17, 76, 12.848], target: [-0.028, 1.132, -1.044], field: 20.41 };
let place: HTMLElement;
let states: string[];
let library: () => Promise<unknown>;
const settle = async () => {
  for (let n = 0; n < 5; n++) await new Promise((done) => setTimeout(done, 20));
};
const viewer = () => place.querySelector('model-viewer') as HTMLElement & Record<string, any>;
const make = (more: object = {}) => solidFigure({ place, file: '/cat.glb', alt: 'A cat', room: '/room.hdr', view, library: () => library(), change: (next: string) => states.push(next), ...more });

/** What <model-viewer> does, without drawing. */
const born = () => {
  const one = viewer();
  Object.assign(one, { play: vi.fn(), pause: vi.fn(), jumpCameraToGoal: vi.fn() });
  return one;
};

beforeEach(() => {
  document.body.innerHTML = '<div></div>';
  place = document.body.firstElementChild as HTMLElement;
  states = [];
  library = vi.fn(async () => {});
});

describe('a figure that takes the place of its picture', () => {
  it('starts where the picture was taken from, and stays still until it is there', async () => {
    const figure = make();
    void figure.show();
    await settle();
    expect(states).toEqual(['loading']);
    const one = born();
    expect(one.getAttribute('camera-orbit')).toBe('-17deg 76deg 12.848m');
    expect(one.getAttribute('camera-target')).toBe('-0.028m 1.132m -1.044m');
    expect(one.getAttribute('field-of-view')).toBe('20.41deg');
    expect(one.getAttribute('environment-image')).toBe('/room.hdr');
    expect(one.inert).toBe(true);
    one.dispatchEvent(new Event('load'));
    await settle();
    expect(states).toEqual(['loading', 'solid']);
    expect(one.inert).toBe(false);
    expect(place.dataset.solid).toBe('true');
  });

  it('is made once: before anybody asks, and not again after going back', async () => {
    const figure = make();
    void figure.prepare();
    await settle();
    const one = born();
    one.dispatchEvent(new Event('load'));
    await settle();
    expect(states).toEqual([]);
    await figure.show();
    expect(states).toEqual(['loading', 'solid']);
    figure.hide();
    expect(states.at(-1)).toBe('flat');
    expect(viewer()).toBe(one);
    await figure.show();
    expect(viewer()).toBe(one);
    expect(library).toHaveBeenCalledTimes(1);
  });

  it('moves once when it is shown, and not at all for those who want it still', async () => {
    const run = async (still: boolean) => {
      place.innerHTML = '';
      const figure = make({ animation: 'fall-asleep', still });
      void figure.show();
      await settle();
      const one = born();
      expect(one.hasAttribute('autoplay')).toBe(false);
      one.dispatchEvent(new Event('load'));
      await settle();
      return one.play;
    };
    expect(await run(false)).toHaveBeenCalledWith({ repetitions: 1 });
    expect(await run(true)).not.toHaveBeenCalled();
  });

  it('says so when it cannot be loaded, and can be tried again', async () => {
    library = vi.fn().mockRejectedValueOnce(new Error('offline')).mockResolvedValue(undefined);
    const figure = make();
    await figure.show();
    expect(states).toEqual(['loading', 'failed']);
    void figure.show();
    await settle();
    const one = born();
    one.dispatchEvent(new Event('error'));
    await settle();
    expect(states).toEqual(['loading', 'failed', 'loading', 'failed']);
    expect(viewer()).toBeNull();
  });

  it('does not wait forever, for example without a graphics chip', async () => {
    const figure = make({ patience: 30 });
    await figure.show();
    expect(states).toEqual(['loading', 'failed']);
  });

  it('leaves nothing behind when the step is closed', async () => {
    const figure = make();
    void figure.show();
    await settle();
    born();
    figure.close();
    expect(viewer()).toBeNull();
    await settle();
    expect(states).toEqual(['loading']);
  });
});

describe('what is made ready before anybody asks', () => {
  it('depends on the device and on what it costs', () => {
    expect(howReady({ deviceMemory: 8, hardwareConcurrency: 8 })).toBe('all');
    expect(howReady({ hardwareConcurrency: 8 })).toBe('all'); // Safari and Firefox don't tell their memory
    expect(howReady({ deviceMemory: 2, hardwareConcurrency: 8 })).toBe('files');
    expect(howReady({ deviceMemory: 8, hardwareConcurrency: 2 })).toBe('files');
    expect(howReady({ deviceMemory: 8, hardwareConcurrency: 8, connection: { saveData: true } })).toBe('nothing');
    expect(howReady({ deviceMemory: 8, hardwareConcurrency: 8, connection: { effectiveType: '2g' } })).toBe('nothing');
  });
});

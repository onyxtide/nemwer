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
const make = (more: object = {}) => solidFigure({ place, file: '/cat.glb', alt: 'A cat', room: '/room.hdr', view, library: () => library(), can: () => true, change: (next: string) => states.push(next), ...more });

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

  describe('that somebody else leads through its animation', () => {
    const led = async (more: object = {}) => {
      const figure = make({ animation: 'fall-asleep', moment: 2, ...more });
      void figure.show();
      await settle();
      const one = born();
      one.dispatchEvent(new Event('load'));
      await settle();
      return { figure, one };
    };

    it('stands at its moment, and does not start to move by itself', async () => {
      const { one } = await led();
      expect(one.currentTime).toBe(2);
      expect(one.play).not.toHaveBeenCalled();
    });

    it('moves from one moment to another, backwards too', async () => {
      const { figure, one } = await led();
      figure.move(2, 1.9);
      expect(one.currentTime).toBeGreaterThan(1.9);
      await vi.waitFor(() => expect(one.currentTime).toBe(1.9));
      figure.move(3.5, 3.55);
      await vi.waitFor(() => expect(one.currentTime).toBe(3.55));
    });

    it('goes on from where it is when somebody changes their mind', async () => {
      const { figure, one } = await led();
      figure.move(2, 0);
      await new Promise((done) => setTimeout(done, 60));
      const middle = one.currentTime;
      expect(middle).toBeLessThan(2);
      figure.move(0, 2);
      expect(one.currentTime).toBe(middle);
    });

    it('is there at once behind the picture, and for those who want it still', async () => {
      const { figure, one } = await led({ still: true });
      figure.move(2, 0);
      expect(one.currentTime).toBe(0);
      figure.hide();
      figure.move(0, 5.2);
      expect(one.currentTime).toBe(5.2);
    });

    it('has the right moment even when it was moved before it was made', async () => {
      const figure = make({ animation: 'fall-asleep', moment: 2 });
      figure.move(3.5, 5.2);
      figure.describe('A sleeping cat');
      void figure.show();
      await settle();
      const one = born();
      one.dispatchEvent(new Event('load'));
      await settle();
      expect(one.currentTime).toBe(5.2);
      expect(one.getAttribute('alt')).toBe('A sleeping cat');
    });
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

  it('does not wait forever', async () => {
    const figure = make({ patience: 30 });
    await figure.show();
    expect(states).toEqual(['loading', 'failed']);
  });

  it('loads nothing in a browser that cannot draw in 3D, and says that at once', async () => {
    const figure = make({ can: () => false });
    await figure.prepare();
    expect(states).toEqual(['never']);
    await figure.show();
    expect(states).toEqual(['never', 'never']);
    expect(library).not.toHaveBeenCalled();
    expect(viewer()).toBeNull();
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
  it('is everything, only the files, or nothing', async () => {
    const get = vi.spyOn(globalThis, 'fetch').mockResolvedValue(new Response());
    await make().prepare('nothing');
    expect(library).not.toHaveBeenCalled();
    await make().prepare('files');
    expect(library).toHaveBeenCalledTimes(1);
    expect(get).toHaveBeenCalledWith('/cat.glb');
    expect(viewer()).toBeNull();
    get.mockRestore();
  });

  it('depends on the device and on what it costs', () => {
    expect(howReady({ deviceMemory: 8, hardwareConcurrency: 8 })).toBe('all');
    expect(howReady({ hardwareConcurrency: 8 })).toBe('all'); // Safari and Firefox don't tell their memory
    expect(howReady({ deviceMemory: 2, hardwareConcurrency: 8 })).toBe('files');
    expect(howReady({ deviceMemory: 8, hardwareConcurrency: 2 })).toBe('files');
    expect(howReady({ deviceMemory: 8, hardwareConcurrency: 8, connection: { saveData: true } })).toBe('nothing');
    expect(howReady({ deviceMemory: 8, hardwareConcurrency: 8, connection: { effectiveType: '2g' } })).toBe('nothing');
  });
});

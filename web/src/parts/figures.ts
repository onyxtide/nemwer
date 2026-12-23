/** The pictures of the stone figures, as files of their own. */
import bull from '../../../design/figures/bull-front.webp';
import bullSide from '../../../design/figures/bull-side.webp';
import sun from '../../../design/figures/sun.webp';
import catAlive from '../../../design/figures/cat-alive.webp';

export { bull, bullSide, sun };

const stages = import.meta.glob<string>('../../../design/figures/cat-{raw,1-of-8,2-of-8,3-of-8,4-of-8,5-of-8,6-of-8,7-of-8,polished}.webp', { query: '?url', import: 'default', eager: true });
const cat = (name: string) => stages[`../../../design/figures/cat-${name}.webp`]!;

export interface Stages {
  /** From raw stone to the last polished part. */
  stone: string[];
  alive: string;
  /** The width of a picture divided by its height. */
  shape: { stone: number; alive: number };
}

/** The animals that are drawn already, by the name that a chapter uses. */
export const ANIMALS: Record<string, Stages> = {
  cat: {
    stone: [cat('raw'), ...[1, 2, 3, 4, 5, 6, 7].map((n) => cat(`${n}-of-8`)), cat('polished')],
    alive: catAlive,
    shape: { stone: 600 / 940, alive: 800 / 940 },
  },
};

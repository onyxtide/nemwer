import { bull, sun } from './figures';

// The height of the sun between the horns, in heights of the sun itself (design/figures.md).
const HEIGHTS: [share: number, down: number][] = [
  [0, 166], // hidden behind the head, and not visible below it either
  [1 / 3, 102],
  [2 / 3, 65],
  [1, 22],
];

export function sunAt(share: number): number {
  const at = Math.min(1, Math.max(0, share));
  const n = Math.max(1, HEIGHTS.findIndex(([limit]) => at <= limit));
  const [from, high] = HEIGHTS[n - 1]!;
  const [to, low] = HEIGHTS[n]!;
  return high + ((at - from) / (to - from)) * (low - high);
}

const how = (share: number) => (share <= 0 ? 'still down' : share < 0.5 ? 'just showing' : share < 1 ? 'half up' : 'all the way up');

/** The bull of Nemwer, with the sun of the day between its horns. */
export const Bull = ({ share, rising = false }: { share: number; rising?: boolean }) => (
  <div class="bull" role="img" aria-label={`The Nemwer bull. The sun between its horns is ${how(share)}`}>
    <img class={`bull-sun ${rising ? 'rising' : ''}`} src={sun} alt="" width="260" height="260" style={{ transform: `translateY(${sunAt(share).toFixed(1)}%)` }} />
    <img class="bull-body" src={bull} alt="" width="640" height="860" />
  </div>
);

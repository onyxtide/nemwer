/** The sky of your profile: suns on three arches, and your animals on the horizon. */
import type { Subject, Unit } from '../lib/content';
import { chapter } from '../lib/learn';
import type { Idea } from '../lib/sky';
import type { State } from '../lib/state';
import { to } from '../lib/routes';
import { Animal } from '../parts/animal';
import { bullSide } from '../parts/figures';

interface Spot {
  x: number;
  y: number;
  sinking: boolean;
}

function arc(count: number, x0: number, x1: number, y: number, dip: number): [number, number][] {
  if (count <= 0) return [];
  if (count === 1) return [[(x0 + x1) / 2, y]];
  return Array.from({ length: count }, (_, i) => {
    const t = (2 * i) / (count - 1) - 1;
    return [x0 + ((x1 - x0) * i) / (count - 1), y + dip * t * t];
  });
}

const SLOTS = [...arc(15, 64, 1116, 20, 196), ...arc(10, 204, 976, 66, 108), ...arc(7, 336, 844, 110, 60)];

/** Places up to 32 known ideas along three gentle arches across the sky. */
export function Arches({ ideas }: { ideas: Idea[] }) {
  const shown = ideas.slice(0, SLOTS.length);
  const spots: Spot[] = shown.map((idea, n) => {
    const [x, y] = SLOTS[n]!;
    return { x, y, sinking: idea.days === 0 };
  });
  return (
    <svg class="profile-arches" viewBox="0 0 1180 330" aria-hidden="true">
      {spots.map(({ x, y, sinking }, n) =>
        sinking ? (
          <g key={n}>
            <path d={`M${(x - 11).toFixed(1)} ${(y - 1).toFixed(1)}A11 11 0 0 1 ${(x + 11).toFixed(1)} ${(y - 1).toFixed(1)}Z`} fill="var(--nw-gold)" />
            <path
              d={`M${(x - 9.6).toFixed(1)} ${(y + 3).toFixed(1)}A10 10 0 0 0 ${(x + 9.6).toFixed(1)} ${(y + 3).toFixed(1)}`}
              fill="none"
              stroke="var(--nw-edge)"
              stroke-width="2.6"
              stroke-linecap="round"
            />
          </g>
        ) : (
          <circle key={n} cx={x.toFixed(1)} cy={y.toFixed(1)} r="11" fill="var(--nw-gold)" stroke="var(--nw-gold-line)" stroke-width="1.2" />
        ),
      )}
    </svg>
  );
}

export interface HerdAnimal {
  subject: Subject;
  unit: Unit;
  now: ReturnType<typeof chapter>;
}

/** Collects begun chapters with figures, complete animals first. */
export function herdOf(state: State, subjects: Subject[], nowAt: number): HerdAnimal[] {
  return subjects
    .flatMap((subject) => subject.units.map((unit) => ({ subject, unit, now: chapter(state, unit, nowAt) })))
    .filter(({ unit, now }) => now.begun && unit.animal.figure)
    .sort((a, b) => Number(b.now.whole) - Number(a.now.whole) || b.now.known / (b.now.total || 1) - a.now.known / (a.now.total || 1));
}

/** The Nemwer bull and up to two of the learner's animals standing on the horizon. */
export function Herd({ animals }: { animals: HerdAnimal[] }) {
  const first = animals[0];
  const second = animals[1];
  const names = ['the Nemwer bull', ...animals.slice(0, 2).map(({ unit, now }) => `${unit.animal.name} (${now.whole ? 'complete' : 'in progress'})`)];
  return (
    <a class="profile-herd" href={to.profile('animals')} aria-label={`Your animals: ${names.join(', ')}`}>
      <img class="herd-bull" src={bullSide} alt="" width="640" height="860" />
      {first && <Animal animal={first.unit.animal} now={first.now} class="herd-main" />}
      {second && <Animal animal={second.unit.animal} now={second.now} class="herd-side" />}
    </a>
  );
}

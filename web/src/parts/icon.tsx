import type { LessonState } from '../lib/learn';
import { icons, menu, suns } from './drawings';

const Drawing = ({ svg, size, name }: { svg: string | undefined; size: number; name: string }) => (
  <span class={name} aria-hidden="true" style={{ width: `${size}px`, height: `${size}px` }} dangerouslySetInnerHTML={{ __html: svg ?? '' }} />
);

export const Icon = ({ name, size = 24 }: { name: string; size?: number }) => <Drawing name="icon" svg={icons[name]} size={size} />;
export const MenuIcon = ({ name, open }: { name: string; open: boolean }) => <Drawing name="icon" svg={menu[open ? `${name}-open` : name]} size={28} />;

const FILES: Record<LessonState, string> = { later: 'new', new: 'new', ready: 'ready', half: 'half-way', known: 'learned', sinking: 'sinking', mastered: 'mastered' };
export const SUN_WORDS: Record<LessonState, string> = {
  later: 'coming later',
  new: 'not started',
  ready: 'ready to start',
  half: 'half way through',
  known: 'known',
  sinking: 'sinking',
  mastered: 'mastered',
};
/** One idea. Words that say the same stand next to it, or in the label of the group. */
export const Sun = ({ state, size = 32 }: { state: LessonState; size?: number }) => <Drawing name="icon" svg={suns[FILES[state]]} size={size} />;

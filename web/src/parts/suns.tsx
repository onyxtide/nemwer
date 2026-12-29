import type { Chapter } from '../lib/learn';
import { Sun } from './icon';

/** The ideas of a chapter in one line. */
export const Suns = ({ chapter, size = 26 }: { chapter: Chapter; size?: number }) => (
  <span class="suns" role="img" aria-label={`${chapter.known} of ${chapter.total} ideas known${chapter.sinking ? `, ${chapter.sinking} sinking` : ''}`}>
    {chapter.states.map((state) => (
      <Sun state={state} size={size} />
    ))}
  </span>
);

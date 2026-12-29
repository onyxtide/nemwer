import { createContext } from 'preact';
import type { Lesson } from '../lib/content';

/** The lesson that is open, for everything inside of it. */
export const LessonHere = createContext<Pick<Lesson, 'id' | 'sources'> | null>(null);

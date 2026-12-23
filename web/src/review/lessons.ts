import { useEffect, useState } from 'preact/hooks';
import { Missing, source } from '../app/data';
import { lose } from '../app/learner';
import type { Lesson } from '../lib/content';

/** The lessons behind the questions of a round. One that can't be loaded now is `null`. */
export function useLessons(ids: string[]): { lessons: Record<string, Lesson | null>; again(): void } {
  const [lessons, set] = useState<Record<string, Lesson | null>>({});
  const [tries, setTries] = useState(0);
  useEffect(() => {
    let here = true;
    const put = (id: string, lesson: Lesson | null) => here && set((all) => ({ ...all, [id]: lesson }));
    for (const id of ids) {
      if (lessons[id]) continue;
      source.get<Lesson>(`lessons/${id}`).then(
        (lesson) => put(id, lesson),
        (error) => (error instanceof Missing ? lose(id) : put(id, null)),
      );
    }
    return () => {
      here = false;
    };
  }, [ids.join(' '), tries]);
  return { lessons, again: () => setTries((n) => n + 1) };
}

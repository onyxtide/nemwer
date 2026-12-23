/** What the pages show about the person who learns here. All of it comes from the state in this browser. */
import { computed, effect, signal } from '@preact/signals';
import type { Subject } from '../lib/content';
import { subjectOf } from '../lib/content';
import { due, stillNew, suggest, today, type Due } from '../lib/learn';
import { source } from './data';
import { shelf } from './router';
import { clock, ready, state } from './store';

/** The goal of the day, and how far it is reached. */
export const day = computed(() => today(state.value, clock.value, shelf.value ? stillNew(state.value, shelf.value) : Infinity));

/** Lessons and questions that this version of Nemwer doesn't have. They stay in the memory, but nobody can be asked about them. */
const gone = signal<ReadonlySet<string>>(new Set());
export const lose = (name: string): void => {
  gone.value = new Set([...gone.value, name]);
};
export const isThere = ({ key, lesson }: Pick<Due, 'key' | 'lesson'>): boolean => !gone.value.has(key) && !gone.value.has(lesson);

/** The ideas with something to review now. */
export const sinking = computed(() => {
  const cards = due(state.value, clock.value).filter(isThere);
  return { cards, ideas: new Set(cards.map((card) => card.lesson)).size };
});

const begunIds = computed(() => [...new Set(Object.keys(state.value.lessons).map(subjectOf))].sort().join(' '));
const loaded = signal<Record<string, Subject | null>>({});

/** Loads the maps of the subjects that somebody has begun, from the moment on when a page wants to know them. */
export function loadBegun(): () => void {
  return effect(() => {
    if (!ready.value) return;
    for (const id of begunIds.value.split(' ')) {
      if (!id || id in loaded.peek()) continue;
      const put = (subject: Subject | null) => (loaded.value = { ...loaded.peek(), [id]: subject });
      source.get<Subject>(`subjects/${id}`).then(put, () => put(null));
    }
  });
}

/** These maps, with the one of the last lesson first. It is null until all of them are here. */
export const begunSubjects = computed<Subject[] | null>(() => {
  if (!ready.value) return null;
  const ids = begunIds.value.split(' ').filter(Boolean);
  if (ids.some((id) => !(id in loaded.value))) return null;
  const last = (id: string) => Math.max(...Object.entries(state.value.lessons).map(([lesson, record]) => (subjectOf(lesson) === id ? (record.seen ?? record.started) : 0)));
  return ids
    .flatMap((id) => loaded.value[id] ?? [])
    .map((subject) => ({ subject, at: last(subject.id) }))
    .sort((a, b) => b.at - a.at)
    .map(({ subject }) => subject);
});

/** The one lesson to go on with. */
export const next = computed(() => (shelf.value ? suggest(state.value, shelf.value, begunSubjects.value ?? [], clock.value) : null));

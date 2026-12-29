/**
 * What happens to the state when somebody learns, and what can be read from it.
 * Every function returns a new state and leaves the old one as it was.
 */
import type { Lesson, LessonCard, Start, Unit } from './content';
import { isReady, sunsOf } from './content';
import { addDays, dayOf } from './day';
import { daysUntil, fresh, isDue, isMastered, rate, type Grade, type Memory } from './memory';
import { emptyDay, type CardRecord, type DayRecord, type Kept, type LessonRecord, type MixUp, type State } from './state';

/** The parts of a lesson that matter for progress. */
export type Taught = Pick<Lesson, 'id' | 'teaches'> & { kind?: string; cards: { id: string; concept: string }[] };

const addToDay = (state: State, now: number, more: Partial<DayRecord>): State['days'] => {
  const day = dayOf(now);
  const before = state.days[day] ?? emptyDay();
  return {
    ...state.days,
    [day]: {
      ideas: before.ideas + (more.ideas ?? 0),
      reviews: before.reviews + (more.reviews ?? 0),
      right: before.right + (more.right ?? 0),
      seconds: before.seconds + (more.seconds ?? 0),
    },
  };
};

const withLesson = (state: State, id: string, record: LessonRecord): State => ({ ...state, lessons: { ...state.lessons, [id]: record } });

// --- in a lesson ---

export function begin(state: State, lesson: string, now: number): State {
  const before = state.lessons[lesson];
  if (!before) return withLesson(state, lesson, { started: now, seen: now, at: 0, steps: {} });
  // after its end, a lesson starts from the beginning again
  const again = before.done !== undefined && before.step === undefined;
  return withLesson(state, lesson, { ...before, seen: now, ...(again ? { at: 0 } : {}) });
}

export function moveTo(state: State, lesson: string, at: number, step: string, now: number): State {
  const before = state.lessons[lesson] ?? { started: now, at: 0, steps: {} };
  return withLesson(state, lesson, { ...before, at, step, seen: now });
}

export interface Answer {
  lesson: string;
  step: string;
  right: boolean;
  /** Hints that were open when the answer came. */
  hints: number;
  challenge?: boolean;
  /** The concept that the question is about, and the concepts that a wrong answer belongs to. */
  about?: string;
  mixes?: string[];
}

export function answered(state: State, answer: Answer, now: number): State {
  const lesson = state.lessons[answer.lesson] ?? { started: now, at: 0, steps: {} };
  const before = lesson.steps[answer.step];
  const step = {
    tries: (before?.tries ?? 0) + 1,
    right: answer.right,
    first: before ? before.first : answer.right && answer.hints === 0,
    hints: answer.hints,
    at: now,
    ...(answer.challenge ? { challenge: true } : {}),
  };
  const { [answer.step]: _, ...others } = lesson.steps; // so that the newest answer comes last
  const next = withLesson(state, answer.lesson, { ...lesson, steps: { ...others, [answer.step]: step } });
  if (answer.right || !answer.about || !answer.mixes?.length) return next;

  const mixups = { ...state.mixups };
  for (const taken of answer.mixes) {
    if (taken === answer.about) continue;
    const ideas = [answer.about, taken].sort() as [string, string];
    const key = ideas.join('|');
    const known = mixups[key];
    mixups[key] = known?.cleared === undefined && known ? { ...known, times: known.times + 1, at: now } : { ideas, times: 1, at: now };
  }
  return { ...next, mixups };
}

export function hinted(state: State, hint: { lesson: string; step: string; hint: number }, now: number): State {
  const known = state.hints.some((other) => other.lesson === hint.lesson && other.step === hint.step && other.hint === hint.hint);
  return known ? state : { ...state, hints: [...state.hints, { ...hint, at: now }] };
}

/**
 * The end of a lesson: one more idea in the sky, also when an answer was wrong on the way.
 * `how` is "known" for somebody who knew it all before. Their questions come back later.
 */
export function finish(state: State, lesson: Taught, now: number, how: 'learned' | 'known' = 'learned'): State {
  const before = state.lessons[lesson.id] ?? { started: now, at: 0, steps: {} };
  const { step: _, ...record } = before;
  const concepts = { ...state.concepts };
  for (const concept of lesson.teaches) concepts[concept] ??= now;
  const cards = { ...state.cards };
  const first = how === 'known' ? rate(fresh(now), 'easy', now) : fresh(now);
  for (const card of lesson.cards) cards[`${lesson.id}#${card.id}`] ??= { ...first, concept: card.concept };
  return {
    ...state,
    lessons: { ...state.lessons, [lesson.id]: { ...record, at: 0, done: before.done ?? now, times: (before.times ?? 0) + 1, seen: now, ...(lesson.kind === 'checkpoint' ? { checkpoint: true } : {}) } },
    concepts,
    cards,
    days: before.done === undefined ? addToDay(state, now, { ideas: 1 }) : state.days,
  };
}

/** Time spent on a page. A page that was left open counts for ten minutes at most. */
export const spend = (state: State, seconds: number, now: number): State => ({ ...state, days: addToDay(state, now, { seconds: Math.min(600, Math.round(seconds)) }) });

// --- ideas ---

export type LessonState = 'later' | 'new' | 'ready' | 'half' | 'known' | 'sinking' | 'mastered';

const sorted = new WeakMap<State['cards'], Map<string, CardRecord[]>>();
/** The review questions of a lesson. They are sorted once for each state, because a map asks for hundreds of lessons. */
export function cardsOf(state: State, lesson: string): CardRecord[] {
  let all = sorted.get(state.cards);
  if (!all) {
    all = new Map();
    for (const [key, card] of Object.entries(state.cards)) {
      const id = key.slice(0, key.lastIndexOf('#'));
      all.set(id, [...(all.get(id) ?? []), card]);
    }
    sorted.set(state.cards, all);
  }
  return all.get(lesson) ?? [];
}

export const isLearned = (state: State, lesson: string): boolean => state.lessons[lesson]?.done !== undefined;

/** Which of the suns stands for a lesson. */
export function lessonState(state: State, lesson: Pick<LessonCard, 'id' | 'state' | 'after'>, now: number): LessonState {
  const record = state.lessons[lesson.id];
  if (record?.done !== undefined) {
    const cards = cardsOf(state, lesson.id);
    if (cards.some((card) => isDue(card, now))) return 'sinking';
    const passed = Object.values(record.steps).some((step) => step.challenge && step.first);
    return passed || (cards.length > 0 && cards.every(isMastered)) ? 'mastered' : 'known';
  }
  if (!isReady(lesson)) return 'later';
  if (record) return 'half';
  return lesson.after.every((concept) => state.concepts[concept] !== undefined) ? 'ready' : 'new';
}

/** Days until the first question of a lesson comes back: 0 when it is time, null when nothing will. */
export function daysLeft(state: State, lesson: string, now: number): number | null {
  const cards = cardsOf(state, lesson);
  return cards.length ? Math.min(...cards.map((card) => daysUntil(card, now))) : null;
}

export interface Chapter {
  states: LessonState[];
  known: number;
  sinking: number;
  total: number;
  begun: boolean;
  /** Every idea is known, and the checkpoint is passed if there is one. Then the figure of the animal is complete. */
  whole: boolean;
}

/** A chapter in numbers. Its checkpoint is not counted, because it teaches nothing new. */
export function chapter(state: State, unit: Pick<Unit, 'lessons' | 'checkpoint'>, now: number): Chapter {
  const states = unit.lessons.map((lesson) => lessonState(state, lesson, now));
  const known = unit.lessons.filter((lesson) => isLearned(state, lesson.id)).length;
  return {
    states,
    known,
    sinking: states.filter((one) => one === 'sinking').length,
    total: states.length,
    begun: unit.lessons.some((lesson) => state.lessons[lesson.id]),
    whole: known > 0 && known === states.length && (!unit.checkpoint || isLearned(state, unit.checkpoint.id)),
  };
}

/** How many of the parts of a stone are polished: the same share as the ideas that are known, rounded down. The last part, the eyes, waits for the checkpoint. */
export const polished = ({ known, total, whole }: Pick<Chapter, 'known' | 'total' | 'whole'>, parts: number): number =>
  total ? Math.min(Math.floor((known / total) * parts + 1e-9), whole ? parts : parts - 1) : 0;

// --- today ---

/** The goal of the day. `more` is how many lessons can still be learned, because nobody can do more than that. */
export function today(state: State, now: number, more = Infinity): { ideas: number; goal: number; left: number; up: boolean } {
  const ideas = state.days[dayOf(now)]?.ideas ?? 0;
  const goal = Math.min(state.settings.goal, ideas + more);
  return { ideas, goal, left: Math.max(0, goal - ideas), up: ideas >= goal };
}

/** Days learned (an idea finished or a review done) across the last 7 local days, oldest to today. */
export function weekRhythm(state: State, now: number): { days: number; recent: boolean[] } {
  const todayKey = dayOf(now);
  const recent = Array.from({ length: 7 }, (_, idx) => {
    const entry = state.days[addDays(todayKey, idx - 6)];
    return Boolean(entry && (entry.ideas > 0 || entry.reviews > 0));
  });
  return { days: recent.filter(Boolean).length, recent };
}

export interface Next {
  lesson: LessonCard;
  subject: string;
  unit: string;
  why: 'unfinished' | 'next' | 'start';
}

/** What to do now. The subjects come in the order of the shelf, or with the one that somebody was in first. */
export function nextLesson(state: State, subjects: { id: string; units: Unit[] }[], now: number): Next | null {
  const all = subjects.flatMap((subject) => subject.units.flatMap((unit) => sunsOf(unit).map((lesson) => ({ lesson, subject: subject.id, unit: unit.id }))));
  const at = (id: string) => state.lessons[id]?.seen ?? 0;

  const open = all.filter(({ lesson }) => lessonState(state, lesson, now) === 'half').sort((a, b) => at(b.lesson.id) - at(a.lesson.id));
  if (open[0]) return { ...open[0], why: 'unfinished' };

  const waiting = all.filter(({ lesson }) => ['ready', 'new'].includes(lessonState(state, lesson, now)));
  const last = all.filter(({ lesson }) => state.lessons[lesson.id]).sort((a, b) => at(b.lesson.id) - at(a.lesson.id))[0];
  const near = (item: { subject: string; unit: string }) => (last && item.subject === last.subject ? (item.unit === last.unit ? 2 : 1) : 0);
  const ready = (item: { lesson: LessonCard }) => (lessonState(state, item.lesson, now) === 'ready' ? 1 : 0);
  const best = waiting.map((item, n) => ({ item, n })).sort((a, b) => near(b.item) - near(a.item) || ready(b.item) - ready(a.item) || a.n - b.n)[0];
  return best ? { ...best.item, why: last ? 'next' : 'start' } : null;
}

interface Known {
  subjects: { id: string; first: Start | null; ready: number }[];
  start: Start | null;
}

/** How many of the lessons that are ready somebody has not learned yet. */
export const stillNew = (state: State, shelf: Known): number =>
  Math.max(0, shelf.subjects.reduce((sum, subject) => sum + subject.ready, 0) - Object.values(state.lessons).filter((lesson) => lesson.done !== undefined).length);

/** What to do now, when only the subjects that somebody has begun are loaded. */
export function suggest(state: State, shelf: Known, begun: { id: string; units: Unit[] }[], now: number): Next | null {
  const next = nextLesson(state, begun, now);
  if (next) return next;
  const others = [shelf.start, ...shelf.subjects.map((subject) => subject.first)];
  const other = others.find((one) => one && !isLearned(state, one.lesson.id));
  return other ? { ...other, why: Object.keys(state.lessons).length ? 'next' : 'start' } : null;
}

// --- reviews ---

export interface Due {
  /** <lesson>#<card>, or kept:<id> for something that somebody saved. */
  key: string;
  lesson: string;
  memory: Memory;
}

/** Stands before the id of a saved thing in the key of a review. */
export const KEPT = 'kept:';

/** Everything that comes back, with the ones that wait the longest first. */
export function coming(state: State): Due[] {
  const cards = Object.entries(state.cards).map(([key, memory]) => ({ key, lesson: key.split('#')[0]!, memory: memory as Memory }));
  const kept = state.kept.flatMap((item) => (item.memory ? [{ key: KEPT + item.id, lesson: item.lesson, memory: item.memory }] : []));
  return [...cards, ...kept].map((item, n) => ({ item, n })).sort((a, b) => a.item.memory.due - b.item.memory.due || a.n - b.n).map(({ item }) => item);
}

export const due = (state: State, now: number): Due[] => coming(state).filter((item) => isDue(item.memory, now));

export function review(state: State, key: string, grade: Grade, now: number): State {
  const days = addToDay(state, now, { reviews: 1, right: grade === 'forgot' ? 0 : 1 });
  if (key.startsWith(KEPT)) {
    const id = key.slice(KEPT.length);
    return { ...state, days, kept: state.kept.map((item) => (item.id === id && item.memory ? { ...item, memory: rate(item.memory, grade, now) } : item)) };
  }
  const card = state.cards[key];
  if (!card) return state;
  return { ...state, days, cards: { ...state.cards, [key]: { ...rate(card, grade, now), concept: card.concept } } };
}

/** Puts one question back to where it was, after a wrong tap. */
export function undoReview(state: State, before: State, key: string): State {
  const days = before.days;
  if (key.startsWith(KEPT)) {
    const old = before.kept.find((item) => KEPT + item.id === key);
    return { ...state, days, kept: state.kept.map((item) => (old && item.id === old.id ? old : item)) };
  }
  const old = before.cards[key];
  return old ? { ...state, days, cards: { ...state.cards, [key]: old } } : state;
}

// --- slips ---

export interface SecondTry {
  lesson: string;
  step: string;
  hints: number;
  right: boolean;
  at: number;
}

/** Questions that were wrong, or right only with a hint. The newest comes first. */
export function secondTries(state: State): SecondTry[] {
  return Object.entries(state.lessons)
    .flatMap(([lesson, record]) => Object.entries(record.steps).map(([step, { right, hints, at }]) => ({ lesson, step, right, hints, at })))
    .filter((step) => !step.right || step.hints > 0)
    .map((step, n) => ({ step, n }))
    .sort((a, b) => b.step.at - a.step.at || b.n - a.n)
    .map(({ step }) => step);
}

/** Pairs of ideas that were taken for each other at least twice. */
export const mixUps = (state: State): MixUp[] =>
  Object.values(state.mixups)
    .filter((pair) => pair.cleared === undefined && pair.times > 1)
    .sort((a, b) => b.at - a.at);

export function clearMixUp(state: State, one: string, other: string, now: number): State {
  const key = [one, other].sort().join('|');
  const pair = state.mixups[key];
  return pair ? { ...state, mixups: { ...state.mixups, [key]: { ...pair, cleared: now } } } : state;
}

// --- things to keep ---

export type NewKept = Omit<Kept, 'id' | 'at' | 'memory'>;

const idOf = (item: NewKept, now?: number) => [item.kind, item.lesson, item.ref ?? item.step ?? now ?? ''].join(':');

export const findKept = (state: State, item: NewKept): Kept | undefined => state.kept.find((other) => other.id === idOf(item));
export const isKept = (state: State, item: NewKept): boolean => findKept(state, item) !== undefined;

export function keep(state: State, item: NewKept, now: number): State {
  const id = idOf(item, now);
  return state.kept.some((other) => other.id === id) ? state : { ...state, kept: [...state.kept, { ...item, id, at: now }] };
}
export const drop = (state: State, id: string): State => ({ ...state, kept: state.kept.filter((item) => item.id !== id) });
export const putBack = (state: State, item: Kept): State => ({ ...state, kept: [...state.kept.filter((other) => other.id !== item.id), item].sort((a, b) => a.at - b.at) });
export const note = (state: State, id: string, text: string): State => ({
  ...state,
  kept: state.kept.map((item) => {
    if (item.id !== id) return item;
    const { note: _, ...rest } = item;
    return text.trim() ? { ...rest, note: text } : rest;
  }),
});
export function remember(state: State, id: string, on: boolean, now: number): State {
  return {
    ...state,
    kept: state.kept.map((item) => {
      if (item.id !== id) return item;
      const { memory, ...rest } = item;
      return on ? { ...rest, memory: memory ?? fresh(now) } : rest;
    }),
  };
}

// --- numbers for the profile ---

/** Minutes on a usual day are the middle value, so that one long evening doesn't set the measure. */
export function numbers(state: State): { ideas: number; right: number | null; minutes: number | null } {
  const days = Object.values(state.days);
  const reviews = days.reduce((sum, day) => sum + day.reviews, 0);
  const right = days.reduce((sum, day) => sum + day.right, 0);
  const seconds = days.map((day) => day.seconds).filter((time) => time >= 30).sort((a, b) => a - b);
  const middle = seconds.length % 2 ? seconds[(seconds.length - 1) / 2]! : (seconds[seconds.length / 2 - 1]! + seconds[seconds.length / 2]!) / 2;
  return {
    ideas: Object.values(state.lessons).filter((lesson) => lesson.done !== undefined && !lesson.checkpoint).length,
    right: reviews ? right / reviews : null,
    minutes: seconds.length ? Math.max(1, Math.round(middle / 60)) : null,
  };
}

export const setting = (state: State, change: Partial<State['settings']>): State => ({ ...state, settings: { ...state.settings, ...change } });

/** What Nemwer remembers about somebody. It lives on their own device and nowhere else. */
import type { Day } from './day';
import type { Memory } from './memory';

export interface Settings {
  name: string;
  /** New ideas on a day, from 1 to 5. */
  goal: number;
  look: 'dark' | 'light' | 'device';
  /** Text size in lessons, in pixels. */
  size: number;
  aloud: boolean;
  still: boolean;
}

export interface StepRecord {
  tries: number;
  right: boolean;
  /** Right at the first try, without a hint. */
  first: boolean;
  hints: number;
  at: number;
  /** An extra question for those who want more. */
  challenge?: boolean;
}
export interface LessonRecord {
  started: number;
  /** Where to go on: the number and the id of the step. */
  at: number;
  step?: string;
  /** When it was finished for the first time, and how often in all. */
  done?: number;
  times?: number;
  seen?: number;
  /** It asks about a whole chapter and teaches nothing new. */
  checkpoint?: boolean;
  steps: Record<string, StepRecord>;
}
export interface CardRecord extends Memory {
  concept: string;
}
export interface HintRecord {
  lesson: string;
  step: string;
  hint: number;
  at: number;
}
export const KINDS = ['picture', 'formula', 'word', 'question', 'note', 'source'] as const;
export type Kind = (typeof KINDS)[number];
export interface Kept {
  id: string;
  kind: Kind;
  lesson: string;
  step?: string;
  /** Which term, source or formula. */
  ref?: string;
  /** What it is, in words. The picture or formula itself is taken from the lesson. */
  words: string;
  note?: string;
  at: number;
  /** Set when it comes back in the reviews. */
  memory?: Memory;
}
export interface MixUp {
  ideas: [string, string];
  times: number;
  at: number;
  cleared?: number;
}
export interface DayRecord {
  ideas: number;
  reviews: number;
  right: number;
  seconds: number;
}

export interface State {
  settings: Settings;
  /** One lesson is one idea, and one sun in the sky. */
  lessons: Record<string, LessonRecord>;
  /** The concepts that these lessons taught, and since when they are known. */
  concepts: Record<string, number>;
  /** Every question that comes back, under <lesson>#<card>. */
  cards: Record<string, CardRecord>;
  hints: HintRecord[];
  kept: Kept[];
  mixups: Record<string, MixUp>;
  days: Record<Day, DayRecord>;
}

const VERSION = 1;
export const SIZES = { least: 16, usual: 19, most: 26 };

export const emptyState = (): State => ({
  settings: { name: '', goal: 3, look: 'dark', size: SIZES.usual, aloud: false, still: false },
  lessons: {},
  concepts: {},
  cards: {},
  hints: [],
  kept: [],
  mixups: {},
  days: {},
});

export const emptyDay = (): DayRecord => ({ ideas: 0, reviews: 0, right: 0, seconds: 0 });

export const writeState = (state: State): string => JSON.stringify({ app: 'nemwer', version: VERSION, state });

// --- reading ---
// The text can come from an older version, or from a file that somebody picked. So nothing in it is taken on trust.

type Loose = Record<string, unknown>;
const isObject = (value: unknown): value is Loose => typeof value === 'object' && value !== null && !Array.isArray(value);
const isNumber = (value: unknown): value is number => typeof value === 'number' && Number.isFinite(value);
const isText = (value: unknown): value is string => typeof value === 'string';
const number = (value: unknown, otherwise = 0) => (isNumber(value) ? value : otherwise);
const between = (value: number, least: number, most: number) => Math.min(most, Math.max(least, value));

const NAME = '[a-z0-9]+(?:-[a-z0-9]+)*';
const ID = new RegExp(`^${NAME}/${NAME}$`);
const STEP = new RegExp(`^${NAME}$`);
const CARD = new RegExp(`^${NAME}/${NAME}#${NAME}$`);
const DAY = /^\d{4}-\d\d-\d\d$/;

function pick<T>(from: unknown, key: RegExp, read: (value: Loose) => T | null): Record<string, T> {
  const found: Record<string, T> = {};
  if (!isObject(from)) return found;
  for (const [name, value] of Object.entries(from)) {
    const good = key.test(name) && isObject(value) ? read(value) : null;
    if (good) found[name] = good;
  }
  return found;
}
const each = <T>(from: unknown, read: (value: Loose) => T | null): T[] =>
  Array.isArray(from) ? from.filter(isObject).map(read).filter((item) => item !== null) : [];

/** Leaves out the fields that are undefined, so that a state stays equal to itself after writing and reading. */
const clean = <T extends object>(value: T): T => Object.fromEntries(Object.entries(value).filter(([, field]) => field !== undefined)) as T;

function readMemory(from: unknown): Memory | null {
  if (!isObject(from) || !isNumber(from.due)) return null;
  const optional = (name: string) => (isNumber(from[name]) ? (from[name] as number) : undefined);
  return clean({
    due: from.due,
    stability: optional('stability'),
    difficulty: optional('difficulty'),
    last: optional('last'),
    reviews: optional('reviews'),
    lapses: optional('lapses'),
  });
}

function readSettings(from: unknown): Settings {
  const usual = emptyState().settings;
  if (!isObject(from)) return usual;
  return {
    name: isText(from.name) ? from.name.slice(0, 60) : usual.name,
    goal: between(Math.round(number(from.goal, usual.goal)), 1, 5),
    look: from.look === 'light' || from.look === 'device' ? from.look : 'dark',
    size: between(Math.round(number(from.size, usual.size)), SIZES.least, SIZES.most),
    aloud: from.aloud === true,
    still: from.still === true,
  };
}

const readStep = (from: Loose): StepRecord =>
  clean({
    tries: number(from.tries),
    right: from.right === true,
    first: from.first === true,
    hints: number(from.hints),
    at: number(from.at),
    challenge: from.challenge === true ? true : undefined,
  });

function readLesson(from: Loose): LessonRecord | null {
  if (!isNumber(from.started)) return null;
  return clean({
    started: from.started,
    at: Math.max(0, Math.round(number(from.at))),
    step: isText(from.step) && STEP.test(from.step) ? from.step : undefined,
    done: isNumber(from.done) ? from.done : undefined,
    times: isNumber(from.times) ? from.times : undefined,
    seen: isNumber(from.seen) ? from.seen : undefined,
    checkpoint: from.checkpoint === true ? true : undefined,
    steps: pick(from.steps, STEP, readStep),
  });
}

function readKept(from: Loose): Kept | null {
  if (!isText(from.id) || !isText(from.words) || !isText(from.lesson) || !ID.test(from.lesson)) return null;
  if (!KINDS.includes(from.kind as Kind)) return null;
  return clean({
    id: from.id,
    kind: from.kind as Kind,
    lesson: from.lesson,
    step: isText(from.step) && STEP.test(from.step) ? from.step : undefined,
    ref: isText(from.ref) ? from.ref : undefined,
    words: from.words,
    note: isText(from.note) ? from.note : undefined,
    at: number(from.at),
    memory: readMemory(from.memory) ?? undefined,
  });
}

function readMixUp(from: Loose): MixUp | null {
  const ideas = from.ideas;
  if (!Array.isArray(ideas) || ideas.length !== 2 || !ideas.every((id) => isText(id) && ID.test(id))) return null;
  return clean({ ideas: ideas as [string, string], times: number(from.times), at: number(from.at), cleared: isNumber(from.cleared) ? from.cleared : undefined });
}

/** The state in a text that `writeState` made, or null when it is something else or from a newer version. */
export function readState(text: string): State | null {
  let file: unknown;
  try {
    file = JSON.parse(text);
  } catch {
    return null;
  }
  if (!isObject(file) || file.app !== 'nemwer' || !isObject(file.state)) return null;
  if (!isNumber(file.version) || file.version > VERSION) return null;
  const from = file.state;
  return {
    settings: readSettings(from.settings),
    lessons: pick(from.lessons, ID, readLesson),
    concepts: isObject(from.concepts) ? (Object.fromEntries(Object.entries(from.concepts).filter(([id, at]) => ID.test(id) && isNumber(at))) as Record<string, number>) : {},
    cards: pick(from.cards, CARD, (card) => {
      const memory = readMemory(card);
      return memory && isText(card.concept) && ID.test(card.concept) ? { ...memory, concept: card.concept } : null;
    }),
    hints: each(from.hints, (hint) =>
      isText(hint.lesson) && ID.test(hint.lesson) && isText(hint.step) && STEP.test(hint.step)
        ? { lesson: hint.lesson, step: hint.step, hint: number(hint.hint, 1), at: number(hint.at) }
        : null,
    ),
    kept: each(from.kept, readKept),
    mixups: pick(from.mixups, new RegExp(`^${NAME}/${NAME}\\|${NAME}/${NAME}$`), readMixUp),
    days: pick(from.days, DAY, (day) => ({ ideas: number(day.ideas), reviews: number(day.reviews), right: number(day.right), seconds: number(day.seconds) })),
  };
}

/** The shapes of the lessons and maps, as docs/app-data.md describes them. */

export type Piece =
  | { type: 'text'; text: string }
  | { type: 'strong' | 'emphasis'; content: Piece[] }
  | { type: 'maths'; tex: string; mathml: string; say: string }
  | { type: 'cite'; source: number; evidence: string }
  | { type: 'term'; text: string; term: string }
  | { type: 'gap'; index: number };

export type Block =
  | { type: 'paragraph'; content: Piece[] }
  | { type: 'list'; items: Piece[][] }
  | { type: 'formula'; tex: string; mathml: string; say: string };

export type Blocks = Block[];

export type Level = 'foundations' | 'core' | 'advanced' | 'expert';
export const LEVELS: Level[] = ['foundations', 'core', 'advanced', 'expert'];
export const LEVEL_NAMES: Record<Level, string> = {
  foundations: 'Foundations',
  core: 'Core',
  advanced: 'Advanced',
  expert: 'Expert',
};

// --- pictures ---

export interface Credit {
  /** The number of the source. */
  source: number;
  changes?: string;
  credit_line?: string;
}

export interface Picture {
  type?: 'image';
  alt: string;
  caption?: Blocks;
  /** A drawing of our own, as text. It stands in the page itself, so that it takes the colours of the look. */
  svg?: string;
  file?: string;
  credit?: Credit;
}

export interface Axis {
  label: string;
  from: number;
  to: number;
  as?: 'number' | 'percent';
  scale?: 'log' | 'linear';
}

export interface Plot {
  alt: string;
  x: Axis;
  y: Axis;
  curves?: { label: string; y: string; colour?: string }[];
  points?: { x: string | number; y: string | number; label?: string }[];
}

export interface Graph extends Plot {
  type: 'graph';
  caption?: Blocks;
}

export interface Table {
  type: 'table';
  caption?: Blocks;
  columns: string[];
  rows: Blocks[][];
}

export interface ModelFacts {
  model: string;
  kind: string;
  title: string;
  alt: string;
  file: string;
  poster: string;
  /** Where the poster was taken from: degrees round and down from the top, and metres. */
  view?: { orbit: [number, number, number]; target: [number, number, number]; field: number };
  parts: Record<string, string>;
  animations: Record<string, string>;
  made_by: string;
  licence: string;
  not_to_scale?: string;
  /** Only for the animals of the chapters. */
  polish?: string[];
}
export interface Model extends Partial<Omit<ModelFacts, 'model'>> {
  type: 'model';
  model: string;
  animation?: string;
  caption?: Blocks;
}

export type Visual = (Picture & { type: 'image' }) | Graph | Table | Model;

// --- exercises ---

interface Asked {
  ask: Blocks;
  hints?: Blocks[];
  right?: Blocks;
}
interface Reply {
  say: Blocks;
  mixes_up?: string;
}

export interface Choice extends Asked {
  type: 'choice';
  pick?: 'one' | 'many';
  keep_order?: boolean;
  options: (Reply & { text?: Blocks; picture?: Picture; correct: boolean })[];
}
export type Way = 'up' | 'down' | 'same';
export interface Predict extends Asked {
  type: 'predict';
  change: Blocks;
  items: (Reply & { text: Blocks; goes: Way })[];
}
export interface NumberAnswer extends Asked {
  type: 'number';
  answer: number;
  unit?: string;
  tolerance: number;
  wrong?: (Reply & { answer?: number; above?: number; below?: number })[];
  otherwise?: Blocks;
}
export interface Formula extends Asked {
  type: 'formula';
  answer: string;
  symbols: Record<string, { means: string; from: number; to: number }>;
  wrong?: (Reply & { answer: string })[];
  otherwise?: Blocks;
}
export interface Fill extends Asked {
  type: 'fill';
  text: Blocks;
  gaps: string[];
  tiles: string[];
  wrong?: (Reply & { gap: string; tile?: string })[];
}
export interface Order extends Asked {
  type: 'order';
  /** In the right order. All but the first say why they come after the one before. */
  items: { text: Blocks; say?: Blocks }[];
  ends?: { first: string; last: string };
}
export interface Sort extends Asked {
  type: 'sort';
  groups: { name: string; items: (Reply & { key: string; text: Blocks })[] }[];
}
export interface Label extends Asked {
  type: 'label';
  figure: Picture;
  places: { part: string; name: string; find: string; say?: Blocks }[];
  extra?: string[];
}
export interface Spot extends Asked {
  type: 'spot';
  lines?: (Reply & { text: Blocks; correct: boolean })[];
  figure?: Picture;
  places?: (Reply & { part: string; find: string; correct: boolean })[];
}
export interface Control {
  id: string;
  label: string;
  unit?: string;
  from: number;
  to: number;
  step: number;
  start: number;
}
export interface Explore extends Asked {
  type: 'explore';
  controls: Control[];
  values: { name: string; formula: string }[];
  graph?: Plot;
  readouts: { label: string; value: string; as?: 'number' | 'percent'; unit?: string }[];
  goal: string[];
  wrong?: (Reply & { when: string })[];
  solution?: Record<string, number>;
}

export type Exercise = Choice | Predict | NumberAnswer | Formula | Fill | Order | Sort | Label | Spot | Explore;

// --- a lesson ---

export interface Analogy {
  picture: Blocks;
  stands_for: { here: Blocks; means: Blocks }[];
  stops_working: Blocks;
}

export interface Step {
  id: string;
  title: string;
  text: Blocks;
  about?: string;
  visual?: Visual;
  analogy?: Analogy;
  exercise?: Exercise;
  challenge: boolean;
  unsettled: boolean;
}

/** What is known about a book, a paper or a course. */
export interface Work {
  id: string;
  title: string;
  authors?: string[];
  et_al?: boolean;
  editors?: string[];
  edition?: string;
  institution?: string;
  year?: number;
  kind?: string;
  journal?: string;
  volume?: string;
  issue?: string;
  pages?: string;
  doi?: string;
  pmc?: string;
  tier?: string;
  link?: string;
  licence?: string;
  checked_on?: string;
}

export interface Source extends Work {
  number: number;
  adapted: { parts?: string; changes?: string; credit_line?: string } | null;
  evidence: { id: string; where?: string; link?: string; says: Blocks; quote?: string }[];
}

export interface Card {
  id: string;
  concept: string;
  ask: Blocks;
  answer: Blocks;
}

export interface Lesson {
  id: string;
  kind: string;
  title: string;
  short?: string;
  goal?: string;
  level?: Level;
  unit?: string;
  minutes: number;
  teaches: string[];
  needs: string[];
  language: string;
  licence: string;
  written_by: string;
  state?: string;
  outcomes: Blocks[];
  terms: Record<string, { term: string; means: Blocks }>;
  steps: Step[];
  recap: Blocks[];
  cards: Card[];
  sources: Source[];
  credit_lines: string[];
  /** Its place on the map, and what it teaches. */
  subject: { id: string; title: string };
  chapter: Unit;
  ideas: Idea[];
}

// --- the maps ---

/** A lesson in a list. Only a ready one can be opened. */
export interface LessonCard {
  id: string;
  title: string;
  level: Level;
  state: string;
  minutes?: number;
  /** What to know first, as far as another lesson here teaches it. */
  after: string[];
}

/** A chapter in a list. */
export interface Unit {
  id: string;
  title: string;
  level: Level;
  animal: Pick<Animal, 'model' | 'name' | 'called' | 'figure'>;
  lessons: LessonCard[];
  checkpoint?: LessonCard;
}

/** What there is of an animal: stage-0.webp of raw stone, one picture more for every polished part, and model.glb to turn once it is complete. */
export interface Figure {
  folder: string;
  parts: number;
  /** Where the pictures were taken from. */
  view?: ModelFacts['view'];
}

export interface Animal {
  model: string;
  name: string;
  /** The name in the middle of a sentence: “the cat”. */
  called: string;
  /** Where its pictures are, once somebody has made them. */
  figure?: Figure;
  story: string;
  where?: string;
  link?: string;
  source: Work;
}

/** Another lesson that a lesson builds on or leads to. Without `lesson` it is an idea that none teaches yet. */
export interface Neighbour {
  title: string;
  lesson?: string;
  unit?: string;
  ready?: boolean;
}
export interface MapLesson extends LessonCard {
  short: string;
  goal: string;
  teaches: string[];
  needs: string[];
  builds_on: Neighbour[];
  leads_to: Neighbour[];
}

/** A chapter with its map: data/chapters/<subject>/<unit>.json. */
export interface ChapterMap extends Omit<Unit, 'animal' | 'lessons' | 'checkpoint'> {
  subject: string;
  question: string;
  summary: string;
  animal: Animal;
  lessons: MapLesson[];
  checkpoint?: MapLesson;
  tools?: ToolView[];
}

/** A place in a tool of another scientist, where somebody can try an idea of this chapter. */
export interface ToolView {
  title: string;
  link: string;
  try: string;
  shows: string[];
  large_screen: boolean;
  tool: { title: string; made_by: string; code: string; licence: string };
}

/** One idea that a lesson teaches. */
export interface Idea {
  id: string;
  title: string;
  summary: string;
}

export interface SubjectLine {
  id: string;
  title: string;
  area: string;
  line: string;
}

/** One subject with its chapters: data/subjects/<id>.json. */
export interface Subject extends SubjectLine {
  units: Unit[];
}

/** What many pages know: data/shelf.json. */
export interface Shelf {
  subjects: ShelfSubject[];
  /** The lesson for somebody who comes here for the first time. */
  start: Start | null;
}
export interface Start {
  lesson: LessonCard;
  subject: string;
  unit: string;
}
export interface ShelfSubject extends SubjectLine {
  units: number;
  lessons: number;
  ready: number;
  first: Start | null;
}

/** The works behind all lessons: data/works.json. */
export interface UsedWork extends Work {
  subject: string;
  lessons: { id: string; title: string }[];
}

/** Every sun of a chapter: its lessons, and the checkpoint as the last one. */
export const sunsOf = <T extends LessonCard>(unit: { lessons: T[]; checkpoint?: T }): T[] => (unit.checkpoint ? [...unit.lessons, unit.checkpoint] : unit.lessons);
export const subjectOf = (ref: string): string => ref.split('/')[0] ?? '';
export const isReady = (card: { state: string }): boolean => card.state === 'ready';

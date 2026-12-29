/** Turns the cards of a lesson and the things that somebody saved into questions for the reviews. */
import { show } from '../../../tools/player/graph.js';
import type { Blocks, Exercise, Lesson, Piece, Visual } from './content';
import { KEPT } from './learn';
import type { Kept } from './state';
import { capital, withUnit } from './text';

export interface Question {
  ask: Blocks;
  answer: Blocks;
  /** Belongs to the question. */
  visual?: Visual;
  /** What somebody wrote about it themselves. */
  note?: string;
}

const text = (words: string): Piece => ({ type: 'text', text: words });
const say = (words: string): Blocks => [{ type: 'paragraph', content: [text(words)] }];
/** The words of a short text, to use them inside of another one. */
const inside = (blocks: Blocks): Piece[] => blocks.flatMap((block) => (block.type === 'paragraph' ? block.content : block.type === 'formula' ? [{ ...block, type: 'maths' as const }] : block.items.flat()));
const items = (all: Piece[][]): Blocks => [{ type: 'list', items: all }];

const GOES = { up: ' goes up', down: ' goes down', same: ' stays the same' };

/** The bare answer, without the reason. An exercise that explains itself has none. */
function bare(exercise: Exercise): Blocks {
  switch (exercise.type) {
    case 'choice':
      return exercise.options.filter((option) => option.correct).flatMap((option) => [...(option.text ?? say(option.picture?.alt ?? '')), ...option.say]);
    case 'predict':
      return items(exercise.items.map((item) => [...inside(item.text), text(GOES[item.goes])]));
    case 'number':
      return say(withUnit(show(exercise.answer), exercise.unit));
    case 'formula':
      return [];
    case 'fill': {
      const fill = (piece: Piece): Piece => (piece.type === 'gap' ? { type: 'strong', content: [text(exercise.gaps[piece.index] ?? '')] } : piece);
      return exercise.text.map((block) => (block.type === 'paragraph' ? { ...block, content: block.content.map(fill) } : block.type === 'list' ? { ...block, items: block.items.map((item) => item.map(fill)) } : block));
    }
    case 'order':
      return items(exercise.items.map((item) => inside(item.text)));
    case 'sort':
      return items(exercise.groups.map((group) => [text(`${group.name}: `), ...group.items.flatMap((item, n) => [...(n ? [text(', ')] : []), ...inside(item.text)])]));
    case 'label':
      return items(exercise.places.map((place) => [text(`${place.name}: ${place.find}`)]));
    case 'spot':
      return [
        ...(exercise.lines ?? []).filter((line) => line.correct).flatMap((line) => [...line.text, ...line.say]),
        ...(exercise.places ?? []).filter((place) => place.correct).flatMap((place) => [...say(capital(place.find)), ...place.say]),
      ];
    case 'explore':
      return exercise.controls.flatMap(({ id, label, unit }) => {
        const value = exercise.solution?.[id];
        return value === undefined ? [] : say(`${label}: ${withUnit(show(value), unit)}`);
      });
  }
}

/** The answer to an exercise in words, with the reason. */
export const solution = (exercise: Exercise): Blocks => [...bare(exercise), ...(exercise.right ?? [])];

/** The works that a text stands on, with the facts that it takes from them. */
export function worksIn(blocks: Blocks): { source: number; evidence: string[] }[] {
  const works = new Map<number, Set<string>>();
  const read = (piece: Piece) => {
    if (piece.type === 'strong' || piece.type === 'emphasis') piece.content.forEach(read);
    if (piece.type === 'cite') works.set(piece.source, (works.get(piece.source) ?? new Set()).add(piece.evidence));
  };
  inside(blocks).forEach(read);
  return [...works].map(([source, evidence]) => ({ source, evidence: [...evidence] }));
}

/** Something that was saved, as a question. It is null when the lesson no longer has it. */
export function questionFor(item: Kept, lesson: Lesson): Question | null {
  const question = make(item, lesson);
  return question && item.note ? { ...question, note: item.note } : question;
}

function make({ kind, ref = '', step: name }: Kept, lesson: Lesson): Question | null {
  if (kind === 'word') {
    const word = lesson.terms[ref];
    if (word) return { ask: say(`What does “${word.term}” mean?`), answer: word.means };
    const idea = lesson.ideas.find((one) => one.id === ref);
    return idea ? { ask: say(`What is this about: ${idea.title}?`), answer: say(idea.summary) } : null;
  }
  if (kind === 'source') {
    const work = lesson.sources.find((one) => one.id === ref);
    return work ? { ask: say(`What is in “${work.title}”?`), answer: work.evidence.flatMap((fact) => fact.says) } : null;
  }
  if (ref) {
    const card = lesson.cards.find((one) => one.id === ref);
    return card ? { ask: card.ask, answer: card.answer } : null;
  }
  const step = lesson.steps.find((one) => one.id === name);
  if (!step) return null;
  const { visual, exercise, title } = step;
  if (exercise) return { ask: exercise.ask, answer: solution(exercise), ...(visual ? { visual } : {}) };
  if (visual) return { ask: say('What does this picture show?'), answer: step.text, visual };
  if (kind === 'formula') return { ask: say(`Which formula belongs to “${title}”?`), answer: step.text };
  return { ask: say(`What did this step say: ${title}${/[.!?]$/.test(title) ? '' : '?'}`), answer: step.text };
}

/** The question behind a key of the reviews: a card of the lesson, or something saved. */
export function cardFor(key: string, kept: Kept[], lesson: Lesson): Question | null {
  if (key.startsWith(KEPT)) {
    const item = kept.find((one) => KEPT + one.id === key);
    return item ? questionFor(item, lesson) : null;
  }
  const card = lesson.cards.find((one) => key === `${lesson.id}#${one.id}`);
  return card ? { ask: card.ask, answer: card.answer } : null;
}

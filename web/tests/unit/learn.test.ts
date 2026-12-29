import { describe, expect, it } from 'vitest';
import * as learn from '../../src/lib/learn';
import { emptyState, type State } from '../../src/lib/state';
import type { LessonCard, Unit } from '../../src/lib/content';

const DAY = 86_400_000;
const now = new Date('2026-12-23T18:30:00').getTime();

const cat = {
  id: 'qm/cat',
  teaches: ['qm/superposition', 'qm/born-rule'],
  cards: [
    { id: 'what', concept: 'qm/superposition' },
    { id: 'square', concept: 'qm/born-rule' },
    { id: 'chance', concept: 'qm/born-rule' },
  ],
};
const card = (id: string, after: string[] = [], state = 'ready'): LessonCard => ({ id, title: id, level: 'foundations', state, after });
const catCard = card('qm/cat', ['maths/powers']);
const unit = { id: 'first-look', title: 'First look', lessons: [catCard, card('qm/slit', ['qm/superposition'])] } as unknown as Unit;

const learned = (time = now) => learn.finish(learn.begin(emptyState(), cat.id, time), cat, time);

describe('a lesson', () => {
  it('is half way once somebody has started it, and stays where they left it', () => {
    let state = learn.begin(emptyState(), cat.id, now);
    expect(learn.lessonState(state, catCard, now)).toBe('half');
    state = learn.moveTo(state, cat.id, 4, 'square-rule', now + 1000);
    expect(state.lessons[cat.id]).toMatchObject({ started: now, at: 4, step: 'square-rule' });
    // opening it again changes nothing
    expect(learn.begin(state, cat.id, now + DAY).lessons[cat.id]).toMatchObject({ started: now, at: 4 });
  });

  it('is one more idea in the sky when it is finished, whatever was wrong on the way', () => {
    let state = learn.begin(emptyState(), cat.id, now);
    state = learn.answered(state, { lesson: cat.id, step: 'square-rule', right: false, hints: 0 }, now);
    state = learn.finish(state, cat, now);
    expect(learn.lessonState(state, catCard, now)).toBe('known');
    expect(state.days['2026-12-23']!.ideas).toBe(1);
    expect(Object.keys(state.concepts)).toEqual(cat.teaches);
  });

  it('counts once, also when it is done again', () => {
    const state = learn.finish(learned(), cat, now + 1000);
    expect(state.days['2026-12-23']!.ideas).toBe(1);
    expect(state.lessons[cat.id]!.done).toBe(now);
    expect(state.lessons[cat.id]!.times).toBe(2);
  });

  it('starts from the first step when it is opened after its end', () => {
    const state = learn.begin(learned(), cat.id, now + 5000);
    expect(state.lessons[cat.id]!.at).toBe(0);
    expect(learn.lessonState(state, catCard, now)).toBe('known');
  });

  it('is ready when everything it builds on is known, and can be opened anyway before', () => {
    const slit = unit.lessons[1]!;
    expect(learn.lessonState(emptyState(), slit, now)).toBe('new');
    expect(learn.lessonState(learned(), slit, now)).toBe('ready');
    expect(learn.lessonState(emptyState(), card('x/y'), now)).toBe('ready');
  });

  it('is marked as coming later while it is still being written', () => {
    expect(learn.lessonState(emptyState(), card('x/y', [], 'planned'), now)).toBe('later');
    expect(learn.lessonState(emptyState(), card('x/y', [], 'draft'), now)).toBe('later');
  });
});

describe('an idea', () => {
  it('starts to sink the next day and rises with a review', () => {
    let state = learned();
    const tomorrow = now + DAY;
    expect(learn.due(state, now)).toHaveLength(0);
    expect(learn.due(state, tomorrow).map((item) => item.key)).toEqual(['qm/cat#what', 'qm/cat#square', 'qm/cat#chance']);
    expect(learn.lessonState(state, catCard, tomorrow)).toBe('sinking');

    for (const card of ['what', 'square']) state = learn.review(state, `qm/cat#${card}`, 'good', tomorrow);
    expect(learn.lessonState(state, catCard, tomorrow)).toBe('sinking'); // one more question to go
    state = learn.review(state, 'qm/cat#chance', 'good', tomorrow);
    expect(learn.lessonState(state, catCard, tomorrow)).toBe('known');
    expect(state.days['2026-12-24']).toMatchObject({ reviews: 3, right: 3, ideas: 0 });
  });

  it('stands as high as the question that is closest to being forgotten', () => {
    let state = learned();
    expect(learn.daysLeft(state, cat.id, now)).toBe(1);
    state = learn.review(state, 'qm/cat#what', 'easy', now + DAY);
    expect(learn.daysLeft(state, cat.id, now + DAY)).toBe(0);
    state = learn.review(state, 'qm/cat#square', 'good', now + DAY);
    state = learn.review(state, 'qm/cat#chance', 'easy', now + DAY);
    expect(learn.daysLeft(state, cat.id, now + DAY)).toBe(2);
    expect(learn.daysLeft(state, 'qm/other', now)).toBeNull();
  });

  it('says that a forgotten idea comes back today, also shortly before midnight', () => {
    const late = new Date('2026-12-24T23:55:00').getTime();
    let state = learned();
    for (const [name, grade] of [['what', 'good'], ['square', 'forgot'], ['chance', 'good']] as const) state = learn.review(state, `qm/cat#${name}`, grade, late);
    expect(learn.daysLeft(state, cat.id, late)).toBe(0);
  });

  it('keeps the count of right answers honest', () => {
    const state = learn.review(learned(), 'qm/cat#square', 'forgot', now + DAY);
    expect(state.days['2026-12-24']).toMatchObject({ reviews: 1, right: 0 });
  });

  it('can take a wrong tap back', () => {
    const before = learned();
    const after = learn.review(before, 'qm/cat#square', 'forgot', now + DAY);
    expect(learn.undoReview(after, before, 'qm/cat#square')).toEqual(before);
  });

  it('is mastered once every question lasts for months', () => {
    let state = learned();
    for (const card of ['what', 'square', 'chance']) {
      let time = now + DAY;
      for (let n = 0; n < 4; n++) {
        state = learn.review(state, `qm/cat#${card}`, 'good', time);
        time = state.cards[`qm/cat#${card}`]!.due + 1000;
      }
    }
    expect(learn.lessonState(state, catCard, state.cards['qm/cat#what']!.last! + 1000)).toBe('mastered');
  });

  it('is mastered as well when its challenge was right at the first try', () => {
    const answer = { lesson: cat.id, step: 'find-the-slip', right: true, hints: 0, challenge: true };
    const pass = (more: object) => learn.lessonState(learn.answered(learned(), { ...answer, ...more }, now), catCard, now);
    expect(pass({})).toBe('mastered');
    expect(pass({ hints: 1 })).toBe('known');
    expect(pass({ challenge: false })).toBe('known');
  });

  it('that somebody already knew comes back later than a new one', () => {
    const state = learn.finish(emptyState(), cat, now, 'known');
    expect(learn.lessonState(state, catCard, now)).toBe('known');
    expect(learn.due(state, now + 7 * DAY)).toEqual([]);
    expect(learn.due(state, now + 8 * DAY)).toHaveLength(3);
  });
});

describe('a chapter', () => {
  it('knows how many of its ideas are known and sinking', () => {
    expect(learn.chapter(learned(), unit, now)).toEqual({ states: ['known', 'ready'], known: 1, total: 2, sinking: 0, begun: true, whole: false });
    expect(learn.chapter(learned(), unit, now + DAY)).toMatchObject({ states: ['sinking', 'ready'], known: 1, sinking: 1 });
    expect(learn.chapter(emptyState(), unit, now)).toMatchObject({ known: 0, begun: false });
  });

  it('completes its animal with the last idea, or with the checkpoint if there is one', () => {
    const both = learn.finish(learned(), { id: 'qm/slit', teaches: ['qm/path'], cards: [] }, now);
    expect(learn.chapter(learned(), unit, now).whole).toBe(false);
    expect(learn.chapter(both, unit, now).whole).toBe(true);
    const whole = { ...unit, checkpoint: card('qm/checkpoint') } as Unit;
    expect(learn.chapter(both, whole, now)).toMatchObject({ known: 2, total: 2, whole: false });
    const passed = learn.finish(both, { id: 'qm/checkpoint', kind: 'checkpoint', teaches: ['qm/path'], cards: [] }, now);
    expect(learn.chapter(passed, whole, now)).toMatchObject({ known: 2, total: 2, whole: true });
    // it is no idea of its own, but it counts for the goal of the day
    expect(learn.numbers(passed).ideas).toBe(2);
    expect(learn.today(passed, now).ideas).toBe(3);
  });

  it('polishes the same share of the stone, rounded down', () => {
    const parts = (known: number, total: number, parts: number, whole = known === total) => learn.polished({ known, total, whole }, parts);
    expect(parts(0, 3, 6)).toBe(0);
    // the example of the design: five ideas and nine parts
    expect([1, 2, 3, 4, 5].map((known) => parts(known, 5, 9))).toEqual([1, 3, 5, 7, 9]);
    expect(parts(3, 3, 4)).toBe(4);
    expect(parts(0, 0, 4, false)).toBe(0);
  });

  it('keeps the last part, the eyes, for the checkpoint', () => {
    expect(learn.polished({ known: 5, total: 5, whole: false }, 9)).toBe(8);
    expect(learn.polished({ known: 5, total: 5, whole: true }, 9)).toBe(9);
  });
});

describe('today', () => {
  it('raises the sun with every new idea until the goal is reached', () => {
    const goal = (state: State) => learn.today({ ...state, settings: { ...state.settings, goal: 2 } }, now);
    const more = learn.finish(learned(), { id: 'qm/slit', teaches: ['qm/path'], cards: [] }, now);
    const most = learn.finish(more, { id: 'qm/spin', teaches: ['qm/spin'], cards: [] }, now);
    expect(goal(emptyState())).toEqual({ ideas: 0, goal: 2, left: 2, up: false });
    expect(goal(learned())).toEqual({ ideas: 1, goal: 2, left: 1, up: false });
    expect(goal(more)).toEqual({ ideas: 2, goal: 2, left: 0, up: true });
    expect(goal(most)).toEqual({ ideas: 3, goal: 2, left: 0, up: true });
  });

  it('starts at zero again on the next day, without punishing anybody', () => {
    expect(learn.today(learned(), now + DAY).ideas).toBe(0);
  });

  it('never asks for more ideas than there are lessons', () => {
    expect(learn.today(emptyState(), now, 1)).toEqual({ ideas: 0, goal: 1, left: 1, up: false });
    expect(learn.today(learned(), now, 0)).toEqual({ ideas: 1, goal: 1, left: 0, up: true });
    expect(learn.today(emptyState(), now, 0)).toEqual({ ideas: 0, goal: 0, left: 0, up: true });
  });
});

describe('what to do now', () => {
  const light = { ...catCard, id: 'physics/light', needs: [] };
  const start = { lesson: light, subject: 'physics', unit: 'waves' };
  const shelf = {
    start,
    subjects: [
      { id: 'maths', first: null, ready: 0 },
      { id: 'qm', first: { lesson: catCard, subject: 'qm', unit: 'cat' }, ready: 2 },
      { id: 'physics', first: start, ready: 1 },
    ],
  };
  const qm = { id: 'qm', units: [unit] };

  it('starts newcomers with the lesson that the shelf picked for them', () => {
    expect(learn.suggest(emptyState(), shelf, [], now)).toMatchObject({ lesson: { id: 'physics/light' }, why: 'start' });
  });
  it('stays in the subject that somebody is in', () => {
    expect(learn.suggest(learned(), shelf, [qm], now)).toMatchObject({ lesson: { id: 'qm/slit' }, why: 'next' });
  });
  it('offers another subject when this one has nothing more', () => {
    const done = learn.finish(learned(), { id: 'qm/slit', teaches: [], cards: [] }, now);
    expect(learn.suggest(done, shelf, [qm], now)).toMatchObject({ lesson: { id: 'physics/light' }, subject: 'physics' });
    const all = learn.finish(done, { id: 'physics/light', teaches: [], cards: [] }, now);
    expect(learn.suggest(all, shelf, [qm], now)).toBeNull();
  });
  it('counts the lessons that can still be learned', () => {
    expect(learn.stillNew(emptyState(), shelf)).toBe(3);
    expect(learn.stillNew(learned(), shelf)).toBe(2);
  });
});

describe('the next lesson', () => {
  const subjects = [{ id: 'qm', units: [unit] }];

  it('goes on with a lesson that was started', () => {
    const state = learn.moveTo(learn.begin(emptyState(), 'qm/slit', now), 'qm/slit', 2, 's', now);
    expect(learn.nextLesson(state, subjects, now)).toMatchObject({ lesson: { id: 'qm/slit' }, why: 'unfinished' });
  });

  it('then takes the next one of the same chapter that is ready', () => {
    expect(learn.nextLesson(learned(), subjects, now)).toMatchObject({ lesson: { id: 'qm/slit' }, why: 'next' });
  });

  it('starts with a lesson that needs the least when nothing is known', () => {
    const start = [{ id: 'qm', units: [{ ...unit, lessons: [unit.lessons[1]!, catCard] } as Unit] }];
    expect(learn.nextLesson(emptyState(), start, now)?.lesson.id).toBe('qm/slit');
  });

  it('never offers one that is not written yet', () => {
    const planned = { ...unit, lessons: [catCard, card('qm/slit', [], 'planned')] } as Unit;
    expect(learn.nextLesson(learned(), [{ id: 'qm', units: [planned] }], now)).toBeNull();
  });
});

describe('slips and hints', () => {
  it('collects the steps that wait for a second try', () => {
    let state = learn.begin(emptyState(), cat.id, now);
    state = learn.answered(state, { lesson: cat.id, step: 'a', right: true, hints: 0 }, now);
    state = learn.answered(state, { lesson: cat.id, step: 'b', right: false, hints: 0 }, now);
    state = learn.hinted(state, { lesson: cat.id, step: 'c', hint: 1 }, now);
    state = learn.answered(state, { lesson: cat.id, step: 'c', right: true, hints: 1 }, now);
    expect(learn.secondTries(state).map((item) => item.step)).toEqual(['c', 'b']);
    // a right answer without a hint clears it
    state = learn.answered(state, { lesson: cat.id, step: 'b', right: true, hints: 0 }, now + 1000);
    expect(learn.secondTries(state).map((item) => item.step)).toEqual(['c']);
  });

  it('remembers whether the first try was right', () => {
    let state = learn.begin(emptyState(), cat.id, now);
    state = learn.answered(state, { lesson: cat.id, step: 'b', right: false, hints: 0 }, now);
    state = learn.answered(state, { lesson: cat.id, step: 'b', right: true, hints: 0 }, now);
    expect(state.lessons[cat.id]!.steps.b).toMatchObject({ tries: 2, right: true, first: false });
  });

  it('notices which two ideas somebody mixes up, in either order', () => {
    let state = learn.begin(emptyState(), cat.id, now);
    const slip = (about: string, taken: string) => {
      state = learn.answered(state, { lesson: cat.id, step: 'b', right: false, hints: 0, about, mixes: [taken] }, now);
    };
    slip('qm/amplitude', 'qm/probability');
    expect(learn.mixUps(state)).toEqual([]); // once can happen to anybody
    slip('qm/probability', 'qm/amplitude');
    expect(learn.mixUps(state)).toMatchObject([{ ideas: ['qm/amplitude', 'qm/probability'], times: 2 }]);
    state = learn.clearMixUp(state, 'qm/amplitude', 'qm/probability', now);
    expect(learn.mixUps(state)).toEqual([]);
  });
});

describe('things to keep', () => {
  const word = { kind: 'word', lesson: cat.id, step: 'b', ref: 'born-rule', words: 'Born rule' } as const;

  it('keeps a thing once, and gives it back when it was removed by mistake', () => {
    let state = learn.keep(emptyState(), word, now);
    state = learn.keep(state, word, now);
    expect(state.kept).toHaveLength(1);
    expect(learn.isKept(state, word)).toBe(true);
    const removed = state.kept[0]!;
    state = learn.drop(state, removed.id);
    expect(learn.isKept(state, word)).toBe(false);
    expect(learn.putBack(state, removed).kept).toEqual([removed]);
  });

  it('brings it back in the reviews only when somebody asks for that', () => {
    let state = learn.keep(emptyState(), word, now);
    const id = state.kept[0]!.id;
    expect(learn.due(state, now + 3 * DAY)).toEqual([]);
    state = learn.remember(state, id, true, now);
    expect(learn.due(state, now + DAY)).toMatchObject([{ key: `kept:${id}`, lesson: cat.id }]);
    state = learn.review(state, `kept:${id}`, 'good', now + DAY);
    expect(learn.due(state, now + DAY)).toEqual([]);
    expect(learn.due(state, now + 3 * DAY)).toHaveLength(1);
    state = learn.remember(state, id, false, now);
    expect(learn.due(state, now + 3 * DAY)).toEqual([]);
  });

  it('holds a note in the words of the person', () => {
    let state = learn.keep(emptyState(), word, now);
    state = learn.note(state, state.kept[0]!.id, 'square it!');
    expect(state.kept[0]!.note).toBe('square it!');
  });
});

describe('numbers for the profile', () => {
  it('says how many reviews were right and how long a usual day is', () => {
    let state = emptyState();
    expect(learn.numbers(state)).toEqual({ ideas: 0, right: null, minutes: null });
    state = learn.finish(state, cat, now);
    state = learn.review(state, 'qm/cat#what', 'good', now + DAY);
    state = learn.review(state, 'qm/cat#square', 'forgot', now + DAY);
    state = learn.spend(state, 600, now);
    state = learn.spend(state, 60, now + DAY);
    state = learn.spend(state, 300, now + 2 * DAY);
    expect(learn.numbers(state)).toEqual({ ideas: 1, right: 0.5, minutes: 5 });
  });

  it('does not count a page that was left open for hours', () => {
    expect(learn.spend(emptyState(), 7200, now).days['2026-12-23']!.seconds).toBe(600);
  });
});

it('never changes the state it was given', () => {
  const before = emptyState();
  const copy = structuredClone(before);
  learn.finish(learn.begin(before, cat.id, now), cat, now);
  learn.keep(before, { kind: 'note', lesson: cat.id, words: 'x' }, now);
  learn.spend(before, 20, now);
  expect(before).toEqual(copy);
});

describe('weekly rhythm', () => {
  it('counts days with ideas or reviews across the last 7 local days only', () => {
    let state = emptyState();
    expect(learn.weekRhythm(state, now)).toEqual({ days: 0, recent: [false, false, false, false, false, false, false] });
    state = learn.finish(state, cat, now - 6 * DAY);
    state = learn.review(state, 'qm/cat#what', 'good', now - 2 * DAY);
    state = learn.review(state, 'qm/cat#what', 'good', now);
    state = learn.spend(state, 300, now - DAY); // time alone does not count as an idea/review
    state.days['2026-12-10'] = { ideas: 2, reviews: 3, right: 3, seconds: 600 }; // older than 7 days
    expect(learn.weekRhythm(state, now)).toEqual({ days: 3, recent: [true, false, false, false, true, false, true] });
  });
});

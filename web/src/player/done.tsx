/** The end of a lesson: the sun of the day rises, and one more part of the animal is polished. */
import type { Ref } from 'preact';
import { useEffect, useState } from 'preact/hooks';
import { day, loadBegun, next as nextUp } from '../app/learner';
import { clock, state } from '../app/store';
import type { Lesson } from '../lib/content';
import { chapter, daysLeft } from '../lib/learn';
import { to } from '../lib/routes';
import { capital, plural } from '../lib/text';
import { Animal, hasFigure } from '../parts/animal';
import { Bull } from '../parts/bull';
import { Inline } from '../parts/words';
import { Keep } from './keep';

/** How things stood right before the end. */
export interface Before {
  /** False when somebody goes through a lesson that they had learned already. */
  first: boolean;
  ideas: number;
  known: number;
  /** They only answered the questions. */
  skipped: boolean;
}

const when = (days: number) => (days <= 0 ? 'today' : days === 1 ? 'tomorrow' : `in ${days} days`);

function titleOf(lesson: Lesson, before: Before | null, up: boolean, woke: boolean, animal: string): string {
  if (before && !before.first) return 'Once more around. Now it sits deeper.';
  if (lesson.kind === 'checkpoint') return woke ? `${capital(animal)} is awake` : 'You passed the checkpoint';
  const idea = 'One more idea is yours.';
  if (before?.skipped) return `You knew it already. ${idea}`;
  return up ? `The sun is up. ${idea}` : idea;
}

interface Props {
  lesson: Lesson;
  before: Before | null;
  heading: Ref<HTMLHeadingElement>;
  onAgain(): void;
}

export function Done({ lesson, before, heading, onAgain }: Props) {
  useEffect(loadBegun, []);
  const { ideas, goal, up } = day.value;
  const ideasOf = lesson.ideas;
  const now = chapter(state.value, lesson.chapter, clock.value);
  const share = goal ? ideas / goal : 1;

  // the sun starts where it stood, and then rises
  const [risen, rise] = useState(before === null);
  useEffect(() => {
    const later = setTimeout(() => rise(true), 60);
    return () => clearTimeout(later);
  }, []);

  const { animal } = lesson.chapter;
  const woke = now.awake && before?.first === true;
  const days = daysLeft(state.value, lesson.id, clock.value);
  const next = nextUp.value;

  return (
    <div class="done">
      <div class="wrap done-row">
        <div class="done-words">
          <h1 class="page-title" ref={heading} tabIndex={-1}>
            {titleOf(lesson, before, up, woke, animal.called)}
          </h1>
          {woke && lesson.kind !== 'checkpoint' && <p class="done-woke">With this one, {animal.called} wakes up. You will find it in your profile.</p>}
          {ideasOf.length > 0 && lesson.kind !== 'checkpoint' && (
            <ul class="done-ideas">
              {ideasOf.map(({ id, title, summary }) => (
                <li key={id}>
                  <span>
                    <strong>{title}</strong>
                    <span class="soft">{summary}</span>
                  </span>
                  <Keep item={{ kind: 'word', lesson: lesson.id, ref: id, words: title }} />
                </li>
              ))}
            </ul>
          )}
          {days !== null && (
            <p class="done-note soft">
              {plural(ideasOf.length || 2, 'It comes', 'They come')} back {when(days)} for a short review, before {plural(ideasOf.length || 2, 'it starts', 'they start')} to sink.
            </p>
          )}
          {!next && <p class="done-note soft">That was the last lesson for now. More of them are being written.</p>}
          <p class="done-buttons">
            {next ? (
              <a class="button" href={to.lesson(next.lesson.id)}>
                Next: {next.lesson.title}
              </a>
            ) : (
              <a class="button" href={to.map(lesson.subject.id, lesson.chapter.id)}>
                Back to the map
              </a>
            )}
            <a class="button bare" href="/today">
              That is enough for today
            </a>
          </p>
        </div>
        <div class="done-figures">
          <div class="horizon" aria-hidden="true" />
          <div class="done-bull">
            <Bull share={risen ? share : (before!.ideas / (goal || 1))} />
            <p>
              <strong>Today</strong>
              {goal > 0 && (
                <span class="soft">
                  {ideas} of {goal} {plural(goal, 'idea')}
                </span>
              )}
            </p>
          </div>
          {hasFigure(animal.model) && (
            <div class="done-animal">
              <div class="done-stages">
                {before && before.known !== now.known && <Animal model={animal.model} name={animal.name} known={before.known} total={now.total} awake={false} class="done-old" />}
                <Animal model={animal.model} name={animal.name} known={now.known} total={now.total} awake={now.awake} class={before && before.known !== now.known ? 'done-new' : ''} />
              </div>
              <p>
                <strong>{animal.name}</strong>
                <span class="soft">
                  {now.known} of {now.total} {plural(now.total, 'idea')}
                </span>
              </p>
            </div>
          )}
        </div>
      </div>
      <div class="done-more">
        <div class="wrap">
          {lesson.recap.length > 0 && (
            <section>
              <h2 class="title">In short</h2>
              <ul class="recap">
                {lesson.recap.map((line) => (
                  <li>
                    <Inline blocks={line} links />
                  </li>
                ))}
              </ul>
            </section>
          )}
          <p class="done-links">
            <button type="button" class="link" onClick={onAgain}>
              Go through it again
            </button>
            <a class="link" href={to.sources(lesson.id)}>
              What this lesson stands on
            </a>
          </p>
        </div>
      </div>
    </div>
  );
}

/** The end of "I already know this" when some answers were not right. */
export const NotYet = ({ lesson, out, heading, right, count, onStart }: { lesson: Lesson; out: string; heading: Ref<HTMLHeadingElement>; right: number; count: number; onStart(): void }) => (
  <div class="done not-yet">
    <div class="wrap done-row">
      <div class="done-words">
        <h1 class="page-title" ref={heading} tabIndex={-1}>
          Some of it is still new to you
        </h1>
        <p class="done-note soft">
          {right} of {count} answers were right straight away. The lesson “{lesson.title}” fills in the rest, in about {lesson.minutes} minutes.
        </p>
        <p class="done-buttons">
          <button type="button" class="button" onClick={onStart}>
            Start the lesson
          </button>
          <a class="button bare" href={out}>
            Back to the map
          </a>
        </p>
      </div>
      <div class="done-figures">
        <div class="horizon" aria-hidden="true" />
        <div class="done-bull">
          <Bull share={day.value.goal ? day.value.ideas / day.value.goal : 1} />
        </div>
      </div>
    </div>
  </div>
);

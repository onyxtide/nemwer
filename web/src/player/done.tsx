/** The end of a lesson: the sun of the day rises, and one more part of the animal is polished. */
import type { Ref } from 'preact';
import { useEffect, useState } from 'preact/hooks';
import { day, loadBegun, next as nextUp } from '../app/learner';
import { clock, keeps, state } from '../app/store';
import type { Lesson } from '../lib/content';
import { chapter, daysLeft } from '../lib/learn';
import { to } from '../lib/routes';
import { capital, count, plural } from '../lib/text';
import { Animal } from '../parts/animal';
import { Bull } from '../parts/bull';
import { Sign } from '../parts/sign';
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

function titleOf(lesson: Lesson, before: Before | null, up: boolean, whole: boolean, animal: string): string {
  if (before && !before.first) return 'Once more around. Now it sits deeper.';
  if (lesson.kind === 'checkpoint') return whole ? `${capital(animal)} is complete` : 'You passed the checkpoint';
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
  const whole = now.whole && before?.first === true;
  const days = daysLeft(state.value, lesson.id, clock.value);
  const next = nextUp.value;

  return (
    <div class="done">
      <div class="wrap done-row">
        <div class="done-words">
          <h1 class="page-title" ref={heading} tabIndex={-1}>
            {titleOf(lesson, before, up, whole, animal.called)}
          </h1>
          {whole && lesson.kind !== 'checkpoint' && <p class="done-whole">With this one, {animal.called} is complete. You will find it in your profile.</p>}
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
          {!keeps.value && <p class="done-note">This browser does not let Nemwer save your progress. Its storage may be full or switched off.</p>}
          {!next && <p class="done-note soft">That was the last lesson for now. More of them are being written.</p>}
          {next ? (
            <div class="done-next-card">
              <Sign subject={next.subject} size={46} />
              <div class="done-next-words">
                <span class="small soft">Up next · {count(next.lesson.minutes ?? 10, 'minute')}</span>
                <strong>{next.lesson.title}</strong>
              </div>
              <div class="done-next-actions">
                <a class="button" href={to.lesson(next.lesson.id)}>
                  Next: {next.lesson.title}
                </a>
                <a class="button bare" href="/today">
                  That is enough for today
                </a>
              </div>
            </div>
          ) : (
            <p class="done-buttons">
              <a class="button" href={to.map(lesson.subject.id, lesson.chapter.id)}>
                Back to the map
              </a>
              <a class="button bare" href="/today">
                That is enough for today
              </a>
            </p>
          )}
        </div>
        <div class="done-figures">
          <div class="horizon" aria-hidden="true" />
          <div class={`done-bull ${risen ? 'is-risen' : ''}`}>
            <span class="done-sun-glow" aria-hidden="true" />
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
          {animal.figure && (
            <div class="done-animal">
              <div class="done-stages">
                {before && before.known !== now.known && <Animal animal={animal} now={{ known: before.known, total: now.total, whole: false }} class="done-old" />}
                <Animal animal={animal} now={now} class={before && before.known !== now.known ? 'done-new' : ''} />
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

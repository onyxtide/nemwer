import { useEffect } from 'preact/hooks';
import { to } from '../lib/routes';
import { chapter } from '../lib/learn';
import { capital, count, plural, small } from '../lib/text';
import { begunSubjects, day, loadBegun, next, sinking } from '../app/learner';
import { shelf } from '../app/router';
import { clock, ready, state } from '../app/store';
import { Bull } from '../parts/bull';
import { Sun } from '../parts/icon';
import { Sign } from '../parts/sign';
import { Suns } from '../parts/suns';

export const head = () => ({ title: 'Today - Nemwer', about: 'Your next lesson, and the ideas that need a review.', listed: false });

const ideas = (n: number, more: boolean) => `${capital(small(n))} ${more ? 'more ' : ''}${plural(n, 'idea')} and the sun is up`;

export default function Today() {
  useEffect(loadBegun, []);
  const { ideas: done, goal, left, up } = day.value;
  const subject = (id: string) => shelf.value?.subjects.find((one) => one.id === id)?.title ?? '';
  const lesson = next.value;
  const waits = ready.value && !begunSubjects.value ? 'waits' : '';
  const title = up ? (goal ? 'The sun is up. That was your day.' : 'You know everything that is here so far') : ideas(left, done > 0);
  const { cards, ideas: low } = sinking.value;

  const chapters = (begunSubjects.value ?? []).flatMap((one) => one.units.map((unit) => ({ subject: one, unit, now: chapter(state.value, unit, clock.value) }))).filter(({ now }) => now.begun);

  return (
    <>
      <div class="sky first today-sky">
        <div class={`wrap above today wait ${waits}`}>
          <div class="today-words">
            <h1 class="page-title">{title}</h1>
            <p class="today-goal soft">
              {goal ? `${done} of ${count(goal, 'idea')} today${goal < state.value.settings.goal ? '' : ', the goal you chose'}` : 'New lessons are on their way. Until then, a short review keeps your suns up.'}
            </p>
          </div>
          <div class="today-bull">
            <Bull share={goal ? done / goal : 1} />
          </div>
          <div class="today-next">
            {lesson && (
              <div class="next">
                <Sign subject={lesson.subject} size={56} />
                <div class="next-words">
                  <h2 class="title">{lesson.lesson.title}</h2>
                  <p class="small soft">
                    {subject(lesson.subject)}, {count(lesson.lesson.minutes ?? 10, 'minute')}
                  </p>
                </div>
                <a class="button wide" href={to.lesson(lesson.lesson.id)}>
                  {lesson.why === 'unfinished' ? 'Go on' : 'Start'}
                </a>
              </div>
            )}
            {low > 0 && (
              <a class="sinking" href="/review">
                <Sun state="sinking" size={38} />
                <span>
                  {count(low, 'idea is', 'ideas are')} sinking
                  <strong>
                    {low === 1 ? 'Lift it' : 'Lift them'} in {count(Math.max(1, Math.round(cards.length / 2.5)), 'minute')}
                  </strong>
                </span>
              </a>
            )}
          </div>
        </div>
        <div class="horizon" />
      </div>

      {chapters.length > 0 && (
        <section class="wrap section">
          <h2 class="title">Go on where you were</h2>
          <ul class="grid">
            {chapters.map(({ subject: one, unit, now }) => (
              <li class="line">
                <a class="chapter-row" href={to.map(one.id, unit.id)}>
                  <Sign subject={one.id} size={50} />
                  <span>
                    <strong>{unit.title}</strong>
                    <span class="small soft">{one.title}</span>
                    <Suns chapter={now} />
                  </span>
                </a>
              </li>
            ))}
          </ul>
        </section>
      )}
      <div class="wrap section">
        <a class="link" href="/subjects">
          See all {shelf.value?.subjects.length} subjects
        </a>
      </div>
    </>
  );
}

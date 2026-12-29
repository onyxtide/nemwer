/** Hints made from the learner's own answers: mix-ups to tell apart and questions to retry. */
import { useState } from 'preact/hooks';
import type { Lesson } from '../lib/content';
import { mixUps, secondTries } from '../lib/learn';
import { to } from '../lib/routes';
import type { State } from '../lib/state';
import { capital, count, plain } from '../lib/text';
import { Words } from '../parts/words';

const fallbackName = (id: string) => capital((id.split('/')[1] ?? id).replaceAll('-', ' '));

function ideaDetails(id: string, lessons: Record<string, Lesson | null>): { title: string; summary?: string } {
  for (const lesson of Object.values(lessons)) {
    const found = lesson?.ideas.find((idea) => idea.id === id);
    if (found) return { title: found.title, summary: found.summary };
  }
  return { title: fallbackName(id) };
}

export function HintsSection({ state, lessons }: { state: State; lessons: Record<string, Lesson | null> }) {
  const pairs = mixUps(state);
  const retries = secondTries(state);
  const [openHint, setOpenHint] = useState<string | null>(null);

  if (!pairs.length && !retries.length) {
    return (
      <section class="profile-block">
        <h2 class="title">Hints for you</h2>
        <p class="small soft">Made from your own answers. Only you can see them.</p>
        <p class="small soft profile-empty">As you answer questions, ideas you mix up and questions where you opened a hint will wait here for a second try.</p>
      </section>
    );
  }

  return (
    <section class="profile-block">
      {pairs.length > 0 && (
        <div class="mixups">
          <h2 class="title">Two ideas you mix up</h2>
          <p class="small soft">Hints come from your own answers. Only you can see them.</p>
          {pairs.map((pair) => {
            const [firstId, secondId] = pair.ideas;
            const first = ideaDetails(firstId, lessons);
            const second = ideaDetails(secondId, lessons);
            const href = `/review?apart=${encodeURIComponent(firstId)}&apart=${encodeURIComponent(secondId)}`;
            return (
              <div key={`${firstId}|${secondId}`} class="mixup-card">
                <div class="mixup-pair">
                  <div>
                    <svg width="44" height="44" viewBox="0 0 48 48" aria-hidden="true">
                      <circle cx="24" cy="24" r="17" fill="none" stroke="var(--nw-edge)" stroke-width="2.6" />
                      <path d="M7 24A17 17 0 0 1 41 24Z" fill="var(--nw-gold)" />
                    </svg>
                    <strong>{first.title}</strong>
                    {first.summary && <p class="small soft">{first.summary}</p>}
                  </div>
                  <div>
                    <svg width="44" height="44" viewBox="0 0 48 48" aria-hidden="true">
                      <circle cx="24" cy="24" r="17" fill="var(--nw-gold)" />
                      <path d="M4 30C10 16 38 16 44 30V44H4Z" fill="var(--nw-edge)" />
                    </svg>
                    <strong>{second.title}</strong>
                    {second.summary && <p class="small soft">{second.summary}</p>}
                  </div>
                </div>
                <a class="button" href={href}>
                  Practise the difference, 1 minute
                </a>
              </div>
            );
          })}
        </div>
      )}

      {retries.length > 0 && (
        <div class={pairs.length > 0 ? 'hints-list-wrap' : ''}>
          <h2 class="title">Hints you opened</h2>
          <p class="small soft">{count(retries.length, 'question waits', 'questions wait')} for a second try.</p>
          <ul class="hints-list">
            {retries.slice(0, 12).map((item) => {
              const key = `${item.lesson}#${item.step}`;
              const lesson = lessons[item.lesson];
              const step = lesson?.steps.find((one) => one.id === item.step);
              const ask = step?.exercise ? plain(step.exercise.ask) : step?.title ?? fallbackName(`/${item.step}`);
              const hints = step?.exercise?.hints ?? [];
              const shown = openHint === key;
              return (
                <li key={key} class="line hint-row">
                  <p class="hint-ask">{ask}</p>
                  {lesson && <p class="small soft">{lesson.title}</p>}
                  {shown && hints.length > 0 && (
                    <div class="hint-reveal small soft">
                      {hints.slice(0, Math.max(1, item.hints)).map((blocks, idx) => (
                        <Words key={idx} blocks={blocks} />
                      ))}
                    </div>
                  )}
                  <div class="hint-actions">
                    <a class="link" href={to.lesson(item.lesson, item.step)}>
                      Try without the hint
                    </a>
                    {hints.length > 0 && (
                      <button type="button" class="link" aria-expanded={shown} onClick={() => setOpenHint(shown ? null : key)}>
                        {shown ? 'Hide the hint' : 'Show the hint'}
                      </button>
                    )}
                  </div>
                </li>
              );
            })}
          </ul>
        </div>
      )}
    </section>
  );
}

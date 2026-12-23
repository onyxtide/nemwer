/** Progress: monthly calendar of suns, summary numbers, and every subject begun. */
import { useState } from 'preact/hooks';
import type { Subject } from '../lib/content';
import { dayOf, monthOf, type Day } from '../lib/day';
import { chapter, numbers } from '../lib/learn';
import { to } from '../lib/routes';
import type { State } from '../lib/state';
import { count } from '../lib/text';
import { Icon } from '../parts/icon';
import { Sign } from '../parts/sign';
import { Suns } from '../parts/suns';

const WEEKDAYS = ['Mo', 'Tu', 'We', 'Th', 'Fr', 'Sa', 'Su'];

function shiftMonth(day: Day, delta: number): Day {
  const [year, month] = day.split('-').map(Number) as [number, number];
  const next = new Date(year, month - 1 + delta, 1);
  return `${next.getFullYear()}-${String(next.getMonth() + 1).padStart(2, '0')}-01`;
}

function DayMark({ kind }: { kind: 'today' | 'full' | 'half' | 'off' }) {
  if (kind === 'today') {
    return (
      <svg width="32" height="32" viewBox="0 0 32 32" aria-hidden="true">
        <path d="M6 19A10 10 0 0 1 26 19Z" fill="var(--nw-gold)" />
        <path d="M2 20.4H30" stroke="var(--nw-ink)" stroke-width="2.6" stroke-linecap="round" />
      </svg>
    );
  }
  if (kind === 'full') {
    return (
      <svg width="32" height="32" viewBox="0 0 32 32" aria-hidden="true">
        <circle cx="16" cy="16" r="11" fill="var(--nw-gold)" stroke="var(--nw-gold-line)" stroke-width="1.2" />
      </svg>
    );
  }
  if (kind === 'half') {
    return (
      <svg width="32" height="32" viewBox="0 0 32 32" aria-hidden="true">
        <path d="M5 19A11 11 0 0 1 27 19Z" fill="var(--nw-gold)" />
      </svg>
    );
  }
  return (
    <svg width="32" height="32" viewBox="0 0 32 32" aria-hidden="true">
      <circle cx="16" cy="16" r="2.6" fill="var(--nw-edge)" />
    </svg>
  );
}

export function Calendar({ state, now }: { state: State; now: number }) {
  const today = now ? dayOf(now) : '2026-12-23';
  const [offset, setOffset] = useState(0);
  const shown = shiftMonth(today, offset);
  const month = monthOf(shown);
  const goal = state.settings.goal;

  return (
    <section class="profile-block">
      <div class="cal-head">
        <h2 class="title">
          {month.name} {month.year !== Number(today.slice(0, 4)) ? month.year : ''}
        </h2>
        <div class="cal-nav">
          <button type="button" class="round" aria-label="Previous month" onClick={() => setOffset((n) => n - 1)}>
            <Icon name="back" size={22} />
          </button>
          <button type="button" class="round" aria-label="Next month" disabled={offset >= 0} onClick={() => setOffset((n) => Math.min(0, n + 1))}>
            <Icon name="more" size={22} />
          </button>
        </div>
      </div>
      <p class="small soft">A whole sun is a day you reached your goal. Days off cost nothing.</p>
      <div class="cal-grid">
        {WEEKDAYS.map((name) => (
          <span key={name} class="cal-week soft" aria-hidden="true">
            {name}
          </span>
        ))}
        {Array.from({ length: month.blanks }, (_, i) => (
          <span key={`blank-${i}`} />
        ))}
        {month.days.map((day) => {
          const dateNum = Number(day.slice(8));
          const record = state.days[day];
          const ideas = record?.ideas ?? 0;
          const reviews = record?.reviews ?? 0;
          const isToday = day === today;
          const future = day > today;
          const full = ideas >= goal;
          const half = !full && (ideas > 0 || reviews > 0);
          const kind = full ? 'full' : isToday ? 'today' : half ? 'half' : 'off';
          const status = isToday
            ? `today, ${count(ideas, 'idea')} of ${goal}`
            : full
              ? 'a full day'
              : half
                ? 'a half day'
                : future
                  ? 'still to come'
                  : 'a day off';
          return (
            <span key={day} class={`cal-day ${isToday ? 'is-today' : ''} ${future ? 'is-future' : ''}`} role="img" aria-label={`${dateNum} ${month.name}: ${status}`}>
              <DayMark kind={kind} />
              <span aria-hidden="true" class={isToday ? '' : 'soft'}>
                {dateNum}
              </span>
            </span>
          );
        })}
      </div>
    </section>
  );
}

export function Stats({ state }: { state: State }) {
  const { right, minutes } = numbers(state);
  if (right === null && minutes === null) {
    return <p class="small soft profile-empty">Finish a lesson or a review and your numbers will appear here.</p>;
  }
  return (
    <dl class="profile-stats">
      {right !== null && (
        <div>
          <dt class="small soft">of your reviews were right</dt>
          <dd>{Math.round(right * 100)}%</dd>
        </div>
      )}
      {minutes !== null && (
        <div>
          <dt class="small soft">on a usual day</dt>
          <dd>{minutes} min</dd>
        </div>
      )}
    </dl>
  );
}

export function BySubject({ state, subjects, now }: { state: State; subjects: Subject[]; now: number }) {
  const rows = subjects
    .map((subject) => {
      const chapters = subject.units.map((unit) => ({ unit, now: chapter(state, unit, now) })).filter((item) => item.now.begun);
      const current = chapters.find((item) => !item.now.awake) ?? chapters.at(-1);
      return current ? { subject, ...current } : null;
    })
    .filter((item): item is NonNullable<typeof item> => item !== null);

  return (
    <section class="profile-section">
      <h2 class="title">By subject</h2>
      <p class="small soft">Every dot is one idea of the chapter you are in.</p>
      {rows.length > 0 ? (
        <ul class="grid">
          {rows.map(({ subject, unit, now: current }) => (
            <li key={subject.id} class="line">
              <a class="chapter-row" href={to.map(subject.id, unit.id)}>
                <Sign subject={subject.id} size={46} />
                <span>
                  <span class="subj-top">
                    <strong>{subject.title}</strong>
                    <span class="small soft">
                      {current.known} of {current.total}
                    </span>
                  </span>
                  <span class="small soft">{unit.title}</span>
                  <Suns chapter={current} />
                </span>
              </a>
            </li>
          ))}
        </ul>
      ) : (
        <p class="small soft profile-empty">
          No subject started yet. <a class="link" href="/subjects">See all subjects</a>
        </p>
      )}
    </section>
  );
}

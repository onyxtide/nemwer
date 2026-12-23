/** Things somebody saved: pictures, formulas, words, questions, notes and sources, with review toggles and notes. */
import { useState } from 'preact/hooks';
import { change, clock } from '../app/store';
import type { Lesson } from '../lib/content';
import { dayOf, daysBetween, sayWhen } from '../lib/day';
import { questionFor } from '../lib/kept';
import { drop, note, putBack, remember } from '../lib/learn';
import { to } from '../lib/routes';
import { KINDS, type Kept, type Kind, type State } from '../lib/state';
import { count, plain } from '../lib/text';
import { Icon, Sun } from '../parts/icon';
import { Sheet } from '../parts/sheet';
import { Words } from '../parts/words';

const LABELS: Record<Kind, string> = {
  picture: 'Pictures',
  formula: 'Formulas',
  word: 'Words',
  question: 'Questions',
  note: 'Notes',
  source: 'Sources',
};

const KIND_SINGLE: Record<Kind, string> = {
  picture: 'Picture',
  formula: 'Formula',
  word: 'Word',
  question: 'Question',
  note: 'Note',
  source: 'Source',
};

function previewOf(item: Kept, lesson: Lesson | null | undefined): string {
  if (item.note) return `“${item.note}”`;
  if (!lesson) return KIND_SINGLE[item.kind];
  const question = questionFor(item, lesson);
  if (!question) return lesson.title;
  const text = plain(item.kind === 'question' ? question.ask : question.answer);
  return text.length > 130 ? `${text.slice(0, 127)}…` : text;
}

function whereOf(item: Kept, lesson: Lesson | null | undefined): string {
  if (!lesson) return KIND_SINGLE[item.kind];
  if (item.kind === 'source') return `${lesson.subject.title}, source`;
  return `${lesson.subject.title}, ${lesson.title}`;
}

function SavedSheet({ item, lesson, now, onClose, onRemove }: { item: Kept; lesson: Lesson | null | undefined; now: number; onClose(): void; onRemove(item: Kept): void }) {
  const question = lesson ? questionFor(item, lesson) : null;
  const on = Boolean(item.memory);
  const dueText = item.memory
    ? `Comes back ${sayWhen(Math.max(0, daysBetween(dayOf(now || Date.now()), dayOf(item.memory.due))))}`
    : 'Let it come back in your reviews';
  const href = item.kind === 'source' ? to.sources(item.lesson) : to.lesson(item.lesson, item.step);

  return (
    <Sheet side title={item.words} onClose={onClose}>
      <p class="small soft saved-where">{whereOf(item, lesson)}</p>
      {question && (
        <div class="saved-preview">
          <Words blocks={item.kind === 'question' ? question.ask : question.answer} />
        </div>
      )}
      <label class="switch-row saved-switch" for="saved-remember">
        <span class="switch-words">
          <strong>Remember it</strong>
          <span class="small soft">{dueText}</span>
        </span>
        <input
          id="saved-remember"
          type="checkbox"
          role="switch"
          class="nw-switch"
          {...({ switch: '' } as Record<string, string>)}
          checked={on}
          onChange={(event) => change((all) => remember(all, item.id, event.currentTarget.checked, Date.now()))}
        />
      </label>
      <label class="saved-note-label" for="saved-note">
        Your note
        <textarea
          id="saved-note"
          rows={3}
          value={item.note ?? ''}
          placeholder="In your own words"
          onInput={(event) => change((all) => note(all, item.id, event.currentTarget.value))}
        />
      </label>
      <div class="saved-sheet-actions">
        <a class="button" href={href} onClick={onClose}>
          {item.kind === 'source' ? 'Open the sources' : 'Back to the lesson'}
        </a>
        <button
          type="button"
          class="button quiet saved-bin"
          aria-label="Remove from saved"
          onClick={() => {
            onRemove(item);
            onClose();
          }}
        >
          <Icon name="bin" size={22} />
        </button>
      </div>
    </Sheet>
  );
}

export function SavedSection({ state, lessons }: { state: State; lessons: Record<string, Lesson | null> }) {
  const [kind, setKind] = useState<'all' | Kind>('all');
  const [openId, setOpenId] = useState<string | null>(null);
  const [removed, setRemoved] = useState<Kept | null>(null);

  const all = [...state.kept].sort((a, b) => b.at - a.at);
  const shown = kind === 'all' ? all : all.filter((item) => item.kind === kind);
  const remembered = all.filter((item) => item.memory).length;
  const openItem = openId ? state.kept.find((item) => item.id === openId) ?? null : null;

  const summary = !all.length
    ? 'Tap the bookmark in any lesson or source to keep it here.'
    : `${count(all.length, 'thing')}. ${remembered ? `${remembered} ${remembered === 1 ? 'comes' : 'come'} back in your reviews.` : 'Tap a ring to bring one back in your reviews.'}`;

  const remove = (item: Kept) => {
    setRemoved(item);
    change((now) => drop(now, item.id));
  };

  return (
    <section class="profile-section">
      <div class="saved-head">
        <div>
          <h2 class="title">Saved</h2>
          <p class="small soft" role="status">
            {summary}
          </p>
        </div>
        {all.length > 0 && (
          <div class="pills saved-pills" role="group" aria-label="Show">
            <button type="button" class="pill" aria-pressed={kind === 'all'} onClick={() => setKind('all')}>
              All
            </button>
            {KINDS.map((one) => (
              <button key={one} type="button" class="pill" aria-pressed={kind === one} onClick={() => setKind(one)}>
                {LABELS[one]}
              </button>
            ))}
          </div>
        )}
      </div>

      {removed && (
        <div class="saved-undo" role="status">
          <span>Removed: {removed.words}</span>
          <button
            type="button"
            class="link"
            onClick={() => {
              change((now) => putBack(now, removed));
              setRemoved(null);
            }}
          >
            Undo
          </button>
        </div>
      )}

      {shown.length > 0 ? (
        <ul class="saved-grid">
          {shown.map((item) => {
            const lesson = lessons[item.lesson];
            const on = Boolean(item.memory);
            return (
              <li key={item.id} class="saved-card">
                <button type="button" class="saved-open" onClick={() => setOpenId(item.id)}>
                  <span class="saved-kind small soft">{KIND_SINGLE[item.kind]}</span>
                  <span class="saved-excerpt">{previewOf(item, lesson)}</span>
                  <strong class="saved-name">{item.words}</strong>
                </button>
                <button
                  type="button"
                  class="round saved-sun"
                  aria-pressed={on}
                  aria-label={`Remember ${item.words}`}
                  title={on ? 'Comes back in reviews' : 'Bring back in reviews'}
                  onClick={() => change((now) => remember(now, item.id, !on, Date.now()))}
                >
                  <Sun state={on ? 'known' : 'new'} size={28} />
                </button>
              </li>
            );
          })}
        </ul>
      ) : all.length > 0 ? (
        <p class="small soft profile-empty">Nothing saved under {LABELS[kind as Kind].toLowerCase()} yet.</p>
      ) : null}

      {openItem && <SavedSheet item={openItem} lesson={lessons[openItem.lesson]} now={clock.value} onClose={() => setOpenId(null)} onRemove={remove} />}
    </section>
  );
}

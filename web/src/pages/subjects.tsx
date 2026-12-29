/** All subjects, and a search over everything that they teach. */
import { signal } from '@preact/signals';
import { useEffect, useRef, useState } from 'preact/hooks';
import { loadBegun, next } from '../app/learner';
import { source } from '../app/data';
import { shelf } from '../app/router';
import { state } from '../app/store';
import type { ShelfSubject } from '../lib/content';
import { subjectOf } from '../lib/content';
import { to } from '../lib/routes';
import { search, type Entry } from '../lib/search';
import { count, soFar } from '../lib/text';
import { Icon } from '../parts/icon';
import { Sign } from '../parts/sign';

export const head = () => ({
  title: 'All subjects - Nemwer',
  about: 'Every subject, from mathematics and physics to robotics, ecology and medicine. The first lessons are ready, and the others are being written.',
});

// in this order they fill a wide screen best, where a row has eight places and a large area takes two rows
const AREAS = ['Maths and physics', 'Computing', 'Medicine', 'Life sciences', 'Chemistry', 'Earth and space', 'Applied sciences'];
const PLACES = 8;
const MOST = 40;

type Status = 'all' | 'ready' | 'mapped';
const STATUSES: { value: Status; label: string }[] = [
  { value: 'all', label: 'All' },
  { value: 'ready', label: 'Ready to learn' },
  { value: 'mapped', label: 'Mapped' },
];

// the words stay when somebody comes back from what they found
const asked = signal('');
const entries = signal<Entry[] | null>(null);
const load = () => {
  if (!entries.value) source.get<Entry[]>('search').then((all) => (entries.value = all), () => {});
};

const isTyping = (target: EventTarget | null) => {
  if (!(target instanceof HTMLElement)) return false;
  return target.isContentEditable || /^(INPUT|TEXTAREA|SELECT)$/.test(target.tagName);
};

const lessonIn = (entry: Entry) => (entry.kind === 'lesson' ? entry.id : entry.kind === 'idea' ? entry.within : undefined);
function address(entry: Entry): string {
  if (entry.kind === 'subject') return to.map(entry.subject);
  if (entry.kind === 'chapter') return to.map(entry.subject, entry.id.split('/')[1]);
  const lesson = lessonIn(entry);
  if (entry.ready && lesson) return to.lesson(lesson);
  const chapter = entry.kind === 'lesson' ? entry.within : entries.value?.find((one) => one.kind === 'lesson' && one.id === entry.within)?.within;
  return to.map(entry.subject, chapter);
}

function Found({ entry, title }: { entry: Entry; title: string }) {
  const lesson = entry.kind === 'idea' && entry.within ? entries.value?.find((one) => one.id === entry.within)?.title : undefined;
  const about = entry.kind === 'subject' ? 'Subject' : [title, entry.kind === 'chapter' ? 'chapter' : lesson ? `in “${lesson}”` : entry.level].filter(Boolean).join(', ');
  return (
    <a class="found line" href={address(entry)}>
      <Sign subject={entry.subject} size={44} />
      <span>
        <strong>{entry.title}</strong>
        <span class="small soft">
          {about}
          {entry.ready ? '' : '. Not written yet'}
        </span>
      </span>
    </a>
  );
}

function Results({ words, subjects }: { words: string; subjects: ShelfSubject[] }) {
  if (!entries.value) return <p class="soft" role="status">Looking…</p>;
  const found = search(entries.value, words, MOST);
  const places = new Set(found.map((entry) => entry.subject)).size;
  return (
    <>
      <p class="soft" role="status">
        {found.length ? `${found.length === MOST ? 'The first ' : ''}${count(found.length, 'result')} in ${count(places, 'subject')}` : `Nothing yet for “${words}”. Try a simpler word.`}
      </p>
      <div class="grid founds">
        {found.map((entry) => (
          <Found key={`${entry.kind} ${entry.id}`} entry={entry} title={subjects.find((one) => one.id === entry.subject)?.title ?? ''} />
        ))}
      </div>
    </>
  );
}

export default function Subjects() {
  useEffect(loadBegun, []);
  useEffect(() => {
    if (asked.value) load();
  }, []);
  const searchBox = useRef<HTMLInputElement>(null);
  const [area, choose] = useState('');
  const [status, setStatus] = useState<Status>('all');

  useEffect(() => {
    const onKey = (event: KeyboardEvent) => {
      if (event.defaultPrevented || event.metaKey || event.ctrlKey || event.altKey) return;
      if (document.querySelector('dialog[open]')) return;
      if (event.key === '/' && !isTyping(event.target)) {
        event.preventDefault();
        load();
        searchBox.current?.focus();
      } else if (event.key === 'Escape' && (document.activeElement === searchBox.current || asked.value)) {
        if (asked.value) {
          event.preventDefault();
          asked.value = '';
        }
      }
    };
    addEventListener('keydown', onKey);
    return () => removeEventListener('keydown', onKey);
  }, []);

  const subjects = shelf.value?.subjects ?? [];
  const matchesStatus = (one: ShelfSubject) => (status === 'ready' ? one.ready > 0 : status === 'mapped' ? one.units > 0 && one.ready === 0 : true);
  const areas = [...new Set([...AREAS, ...subjects.map((one) => one.area)])]
    .map((name) => ({ name, subjects: subjects.filter((one) => one.area === name && matchesStatus(one)) }))
    .filter((one) => one.subjects.length > 0);
  const allAreas = [...new Set([...AREAS, ...subjects.map((one) => one.area)])].filter((name) => subjects.some((one) => one.area === name));
  const begun = new Set(Object.keys(state.value.lessons).map(subjectOf));
  const learnedBySubject = new Map<string, number>();
  for (const [id, record] of Object.entries(state.value.lessons)) {
    if (record.done !== undefined && !record.checkpoint) {
      const subj = subjectOf(id);
      learnedBySubject.set(subj, (learnedBySubject.get(subj) ?? 0) + 1);
    }
  }
  const lesson = next.value;
  const words = asked.value.trim();
  const visibleSubjects = areas.reduce((sum, one) => sum + (area && one.name !== area ? 0 : one.subjects.length), 0);

  return (
    <>
      <div class="sky first">
        <div class="wrap above subjects-top">
          <div class="subjects-ask">
            <h1 class="page-title">What do you want to know?</h1>
            <form role="search" class="search" onSubmit={(event) => event.preventDefault()}>
              <label for="search">
                <Icon name="search" size={26} />
                <span class="hidden">Search subjects and ideas</span>
              </label>
              <input
                ref={searchBox}
                id="search"
                type="search"
                value={asked.value}
                placeholder="A word, an idea, a subject"
                autocomplete="off"
                enterkeyhint="search"
                aria-keyshortcuts="/"
                onFocus={load}
                onInput={(event) => {
                  load();
                  asked.value = event.currentTarget.value;
                }}
              />
            </form>
          </div>
          {lesson && (
            <a class="carry-on wait only-wide" href={to.lesson(lesson.lesson.id)}>
              <Sign subject={lesson.subject} size={56} begun={begun.has(lesson.subject)} />
              <span>
                <span class="small soft">{lesson.why === 'unfinished' ? 'Carry on with' : begun.size ? 'Next for you' : 'A good first lesson'}</span>
                <strong>{lesson.lesson.title}</strong>
              </span>
            </a>
          )}
        </div>
        <div class="horizon" />
      </div>

      <div class="wrap subjects">
        {words ? (
          <Results words={words} subjects={subjects} />
        ) : (
          <>
            <div class="subjects-filters">
              <div class="pills subjects-status" role="group" aria-label="Status">
                {STATUSES.map(({ value, label }) => (
                  <button key={value} type="button" class="pill" aria-pressed={status === value} onClick={() => setStatus(value)}>
                    {label}
                  </button>
                ))}
              </div>
              <div class="pills areas" role="group" aria-label="Areas">
                <button type="button" class="pill" aria-pressed={!area} onClick={() => choose('')}>
                  All areas
                </button>
                {allAreas.map((name) => (
                  <button key={name} type="button" class="pill" aria-pressed={area === name} onClick={() => choose(name)}>
                    {name}
                  </button>
                ))}
              </div>
            </div>
            {visibleSubjects === 0 ? (
              <div class="subjects-empty">
                <p class="soft" role="status">No subjects match this filter yet.</p>
                <button
                  type="button"
                  class="button quiet small"
                  onClick={() => {
                    setStatus('all');
                    choose('');
                  }}
                >
                  Show all subjects
                </button>
              </div>
            ) : (
              <div class="groups-of-subjects" data-filtered={status !== 'all' || area !== '' ? 'true' : undefined}>
                {areas.map(({ name, subjects: some }) => (
                  <section
                    key={name}
                    class="area line"
                    data-off={area !== '' && area !== name}
                    data-large={status === 'all' && some.length > PLACES}
                    style={{ '--tiles': some.length, '--across': some.length > PLACES ? Math.ceil(some.length / 2) : some.length }}
                  >
                    <h2>{name}</h2>
                    <ul>
                      {some.map((one) => {
                        const learned = learnedBySubject.get(one.id) ?? 0;
                        return (
                          <li key={one.id}>
                            <a class={`tile-of-subject ${one.ready ? '' : 'later'}`} href={to.map(one.id)}>
                              <Sign subject={one.id} size={56} begun={begun.has(one.id)} />
                              {one.title}
                              {one.ready > 0 ? (
                                <span class="soft">{count(one.ready, 'lesson')}</span>
                              ) : one.units > 0 ? (
                                <span class="soft">{count(one.units, 'chapter')} planned</span>
                              ) : null}
                              {learned > 0 && <span class="tile-learned">{learned} learned</span>}
                            </a>
                          </li>
                        );
                      })}
                    </ul>
                  </section>
                ))}
              </div>
            )}
            <p class="soft subjects-note">{soFar(subjects)}</p>
          </>
        )}
      </div>
    </>
  );
}

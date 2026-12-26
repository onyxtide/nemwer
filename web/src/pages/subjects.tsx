/** All subjects, and a search over everything that they teach. */
import { signal } from '@preact/signals';
import { useEffect, useState } from 'preact/hooks';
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

// the words stay when somebody comes back from what they found
const asked = signal('');
const entries = signal<Entry[] | null>(null);
const load = () => {
  if (!entries.value) source.get<Entry[]>('search').then((all) => (entries.value = all), () => {});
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
  const [area, choose] = useState('');
  const subjects = shelf.value?.subjects ?? [];
  const areas = [...new Set([...AREAS, ...subjects.map((one) => one.area)])].map((name) => ({ name, subjects: subjects.filter((one) => one.area === name) })).filter((one) => one.subjects.length);
  const begun = new Set(Object.keys(state.value.lessons).map(subjectOf));
  const lesson = next.value;
  const words = asked.value.trim();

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
                id="search"
                type="search"
                value={asked.value}
                placeholder="A word, an idea, a subject"
                autocomplete="off"
                enterkeyhint="search"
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
            <div class="pills areas" role="group" aria-label="Areas">
              <button type="button" class="pill" aria-pressed={!area} onClick={() => choose('')}>
                All
              </button>
              {areas.map(({ name }) => (
                <button type="button" class="pill" aria-pressed={area === name} onClick={() => choose(name)}>
                  {name}
                </button>
              ))}
            </div>
            <div class="groups-of-subjects">
              {areas.map(({ name, subjects: some }) => (
                <section
                  class="area line"
                  data-off={area !== '' && area !== name}
                  data-large={some.length > PLACES}
                  style={{ '--tiles': some.length, '--across': some.length > PLACES ? Math.ceil(some.length / 2) : some.length }}
                >
                  <h2>{name}</h2>
                  <ul>
                    {some.map((one) => (
                      <li>
                        <a class={`tile-of-subject ${one.ready ? '' : 'later'}`} href={to.map(one.id)}>
                          <Sign subject={one.id} size={56} begun={begun.has(one.id)} />
                          {one.title}
                          {one.ready > 0 && <span class="soft">{count(one.ready, 'lesson')}</span>}
                        </a>
                      </li>
                    ))}
                  </ul>
                </section>
              ))}
            </div>
            <p class="soft subjects-note">{soFar(subjects)}</p>
          </>
        )}
      </div>
    </>
  );
}

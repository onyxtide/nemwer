/** Wrong address (404): one clear line, live search, and a way back. */
import { useState } from 'preact/hooks';
import { source } from '../app/data';
import { shelf } from '../app/router';
import { to } from '../lib/routes';
import { search, type Entry } from '../lib/search';
import { count } from '../lib/text';
import { Icon } from '../parts/icon';
import { Sign } from '../parts/sign';

export const frame = 'site';

export const head = () => ({
  title: 'Page not found - Nemwer',
  about: 'This page does not exist. Search Nemwer or go back to the subjects.',
  listed: false,
});

function targetOf(entry: Entry, entries: Entry[]): string {
  if (entry.kind === 'subject') return to.map(entry.subject);
  if (entry.kind === 'chapter') return to.map(entry.subject, entry.id.split('/')[1]);
  const lesson = entry.kind === 'lesson' ? entry.id : entry.within;
  if (entry.ready && lesson) return to.lesson(lesson);
  const chapter = entry.kind === 'lesson' ? entry.within : entries.find((one) => one.kind === 'lesson' && one.id === entry.within)?.within;
  return to.map(entry.subject, chapter);
}

export default function LostPage() {
  const [words, setWords] = useState('');
  const [entries, setEntries] = useState<Entry[] | null>(null);
  const load = () => {
    if (!entries) source.get<Entry[]>('search').then(setEntries, () => {});
  };

  const trimmed = words.trim();
  const found = trimmed && entries ? search(entries, trimmed, 12) : [];
  const subjects = shelf.value?.subjects ?? [];

  return (
    <>
      <div class="sky first">
        <div class="wrap above page-top">
          <h1 class="page-title">There is nothing at this address</h1>
          <p class="lead soft">The link may be old, or the lesson is still being written. Try searching for what you had in mind.</p>
          <form role="search" class="search" onSubmit={(event) => event.preventDefault()}>
            <label for="lost-search">
              <Icon name="search" size={26} />
              <span class="hidden">Search subjects and ideas</span>
            </label>
            <input
              id="lost-search"
              type="search"
              value={words}
              placeholder="A word, an idea, a subject"
              autocomplete="off"
              enterkeyhint="search"
              onFocus={load}
              onInput={(event) => {
                load();
                setWords(event.currentTarget.value);
              }}
            />
          </form>
        </div>
        <div class="horizon" />
      </div>

      <div class="wrap info-body">
        {trimmed && (
          <div class="lost-results">
            <p class="soft" role="status">
              {!entries ? 'Looking…' : found.length ? count(found.length, 'result') : `Nothing yet for “${trimmed}”. Try a simpler word.`}
            </p>
            {entries && found.length > 0 && (
              <div class="grid founds">
                {found.map((entry) => {
                  const title = subjects.find((one) => one.id === entry.subject)?.title ?? '';
                  return (
                    <a key={`${entry.kind}-${entry.id}`} class="found line" href={targetOf(entry, entries)}>
                      <Sign subject={entry.subject} size={44} />
                      <span>
                        <strong>{entry.title}</strong>
                        <span class="small soft">
                          {entry.kind === 'subject' ? 'Subject' : title}
                          {entry.ready ? '' : '. Not written yet'}
                        </span>
                      </span>
                    </a>
                  );
                })}
              </div>
            )}
          </div>
        )}

        <div class="lost-actions">
          <a class="button" href="/subjects">
            See all subjects
          </a>
          <a class="button quiet" href="/today">
            Go to Today
          </a>
          <a class="link" href="/">
            Start page
          </a>
        </div>
      </div>
    </>
  );
}

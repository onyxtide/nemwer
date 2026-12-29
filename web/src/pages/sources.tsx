/** Every book, paper and course that a finished lesson stands on. */
import { useMemo, useState } from 'preact/hooks';
import type { Get } from '../app/data';
import { shelf } from '../app/router';
import { IN_APP, REPOSITORY } from '../app/site';
import type { UsedWork } from '../lib/content';
import { sayDate } from '../lib/day';
import { to } from '../lib/routes';
import { count } from '../lib/text';
import { byline, licence, pmcUrl, published } from '../lib/works';
import { CopyCitation } from '../parts/copy-citation';
import { Icon } from '../parts/icon';
import { Licence } from '../player/cards';

interface Data {
  works: UsedWork[];
}

export const frame = 'site';

export async function load({ get }: { get: Get }): Promise<Data> {
  return { works: await get<UsedWork[]>('works') };
}

export const head = ({ works }: Data) => ({
  title: 'Sources - Nemwer',
  about: `The ${works.length} textbooks, papers and open courses behind the lessons on Nemwer.`,
});

export default function SourcesPage({ data: { works } }: { data: Data }) {
  const [query, setQuery] = useState('');
  const [subject, setSubject] = useState('');
  const subjectTitle = (id: string) => shelf.value?.subjects.find((one) => one.id === id)?.title ?? id;

  const subjects = useMemo(() => {
    const ids = [...new Set(works.map((work) => work.subject))];
    return ids.map((id) => ({ id, title: subjectTitle(id) })).sort((a, b) => a.title.localeCompare(b.title));
  }, [works, shelf.value]);

  const filtered = useMemo(() => {
    const needle = query.trim().toLowerCase();
    return works.filter((work) => {
      if (subject && work.subject !== subject) return false;
      if (!needle) return true;
      const haystack = [
        work.title,
        byline(work, true),
        work.journal,
        work.institution,
        work.doi,
        work.pmc,
        work.licence,
        subjectTitle(work.subject),
        ...work.lessons.map((lesson) => lesson.title),
      ]
        .filter(Boolean)
        .join(' ')
        .toLowerCase();
      return haystack.includes(needle);
    });
  }, [works, query, subject, shelf.value]);

  const hasFilter = Boolean(query.trim() || subject);

  return (
    <>
      <div class="sky first">
        <div class="wrap above page-top">
          <h1 class="page-title">Sources</h1>
          <p class="lead soft">
            Every claim in Nemwer points to a textbook, a course or a peer-reviewed paper. Here are the {count(works.length, 'work')} used in the finished lessons so far.
          </p>
          <p class="sources-trust small">
            Sources are screened against Retraction Watch, Blacklight, and PublicPaper checks before a lesson relies on them.
          </p>
        </div>
        <div class="horizon" />
      </div>

      <div class="wrap info-body">
        <div class="sources-tools">
          <form role="search" class="search sources-search" onSubmit={(event) => event.preventDefault()}>
            <label for="sources-search">
              <Icon name="search" size={24} />
              <span class="hidden">Search sources</span>
            </label>
            <input
              id="sources-search"
              type="search"
              value={query}
              placeholder="Search title, author, journal, DOI or lesson"
              autocomplete="off"
              onInput={(event) => setQuery(event.currentTarget.value)}
            />
          </form>
          <div class="pills sources-pills" role="group" aria-label="Filter by subject">
            <button type="button" class="pill" aria-pressed={!subject} onClick={() => setSubject('')}>
              All
            </button>
            {subjects.map((one) => (
              <button key={one.id} type="button" class="pill" aria-pressed={subject === one.id} onClick={() => setSubject(one.id)}>
                {one.title}
              </button>
            ))}
          </div>
          {hasFilter && (
            <p class="small soft sources-count" role="status">
              {filtered.length ? `Showing ${count(filtered.length, 'work')} of ${works.length}` : `No sources match “${query.trim() || subjectTitle(subject)}”.`}
            </p>
          )}
        </div>

        {filtered.length === 0 ? (
          <div class="sources-empty line">
            <p class="soft">Try a shorter search term or switch back to all subjects.</p>
            <button
              type="button"
              class="button quiet small"
              onClick={() => {
                setQuery('');
                setSubject('');
              }}
            >
              Show all sources
            </button>
          </div>
        ) : (
          <ol class="info-works">
            {filtered.map((work) => {
              const rights = licence(work.licence);
              const pmc = pmcUrl(work.pmc);
              return (
                <li key={`${work.subject}-${work.id}`} class="line info-work">
                  <h2 class="title">{work.title}</h2>
                  <p class="small soft">{[byline(work), published(work)].filter(Boolean).join('. ')}</p>
                  <dl class="record info-record">
                    <div>
                      <dt>Subject</dt>
                      <dd>{subjectTitle(work.subject)}</dd>
                    </div>
                    <div>
                      <dt>Licence</dt>
                      <dd>
                        <Licence id={work.licence} />
                        {rights.open && !/NC/.test(work.licence ?? '') && ', open'}
                      </dd>
                    </div>
                    {work.checked_on && (
                      <div>
                        <dt>Checked</dt>
                        <dd>{sayDate(work.checked_on, '')}</dd>
                      </div>
                    )}
                    <div>
                      <dt>Used in</dt>
                      <dd class="info-used-links">
                        {work.lessons.map((lesson) => (
                          <a key={lesson.id} class="link" href={to.sources(lesson.id)}>
                            {lesson.title}
                          </a>
                        ))}
                      </dd>
                    </div>
                  </dl>
                  <div class="source-actions">
                    {work.link && (
                      <a class="link" href={work.link} target="_blank" rel="noopener">
                        Open the original <Icon name="open-outside" size={20} />
                        <span class="hidden">, in a new tab</span>
                      </a>
                    )}
                    {pmc && (
                      <a class="link" href={pmc} target="_blank" rel="noopener">
                        Read on PubMed Central <Icon name="open-outside" size={20} />
                        <span class="hidden">, in a new tab</span>
                      </a>
                    )}
                    <CopyCitation work={work} />
                  </div>
                </li>
              );
            })}
          </ol>
        )}

        {!IN_APP && (
          <section class="line info-section">
            <h2 class="title">The full catalogue</h2>
            <p>
              Before a lesson is written, its books, courses and papers are checked and listed in our public repository. More than 1,500 are there already, for all 27 subjects.
            </p>
            <p>
              <a class="link" href={`${REPOSITORY}/tree/main/sources`} target="_blank" rel="noopener">
                Browse the source catalogue on GitHub <Icon name="open-outside" size={20} />
              </a>
            </p>
          </section>
        )}
      </div>
    </>
  );
}

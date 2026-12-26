/** Every book, paper and course that a finished lesson stands on. */
import type { Get } from '../app/data';
import { shelf } from '../app/router';
import { IN_APP, REPOSITORY } from '../app/site';
import type { UsedWork } from '../lib/content';
import { sayDate } from '../lib/day';
import { to } from '../lib/routes';
import { count } from '../lib/text';
import { byline, licence, published } from '../lib/works';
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
  const subjectTitle = (id: string) => shelf.value?.subjects.find((one) => one.id === id)?.title ?? id;
  return (
    <>
      <div class="sky first">
        <div class="wrap above page-top">
          <h1 class="page-title">Sources</h1>
          <p class="lead soft">
            Every claim in Nemwer points to a textbook, a course or a peer-reviewed paper. Here are the {count(works.length, 'work')} used in the finished lessons so far.
          </p>
        </div>
        <div class="horizon" />
      </div>

      <div class="wrap info-body">
        <ol class="info-works">
          {works.map((work) => {
            const rights = licence(work.licence);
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
                {work.link && (
                  <p>
                    <a class="link" href={work.link} target="_blank" rel="noopener">
                      Open the original <Icon name="open-outside" size={20} />
                      <span class="hidden">, in a new tab</span>
                    </a>
                  </p>
                )}
              </li>
            );
          })}
        </ol>

        {!IN_APP && (
          <section class="line info-section">
            <h2 class="title">The full catalogue</h2>
            <p>
              Before a lesson is written, its books, courses and papers are checked and listed in our public repository. More than 1,000 are there already, and the newest subjects are still being added.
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

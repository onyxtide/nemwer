/** What a lesson stands on: every fact with the work behind it, what we changed, and who made the lesson. */
import { useState } from 'preact/hooks';
import type { Get } from '../app/data';
import { place } from '../app/router';
import { IN_APP, REPOSITORY } from '../app/site';
import type { Lesson, Source } from '../lib/content';
import { sayDate } from '../lib/day';
import { to } from '../lib/routes';
import { capital, small } from '../lib/text';
import { byline, licence, pmcUrl, published } from '../lib/works';
import { CopyCitation } from '../parts/copy-citation';
import { Icon } from '../parts/icon';
import { Inline } from '../parts/words';
import { Licence } from '../player/cards';
import { Keep } from '../player/keep';

interface Data {
  lesson: Lesson;
}

export async function load({ params, get }: { params: Record<string, string>; get: Get }): Promise<Data> {
  return { lesson: await get<Lesson>(`lessons/${params.subject}/${params.lesson}`) };
}

export const head = ({ lesson }: Data) => ({
  title: `Sources of “${lesson.title}” - Nemwer`,
  about: `The ${lesson.sources.length} works behind the lesson “${lesson.title}”, with the place where each fact stands.`,
});

const MADE: Record<string, string> = {
  ai: 'Drafted by AI. No expert has checked it yet.',
  both: 'Written by people and AI together.',
  person: 'Written by people.',
};

function rights(id: string): string {
  const closed = /-NC/.test(id);
  return `You may copy, change and share it, with credit${closed ? ' and without earning money from it' : ''}, under`;
}

const report = (lesson: Lesson) =>
  `${REPOSITORY}/issues/new?${new URLSearchParams({ title: `Mistake in “${lesson.title}”`, body: `Lesson: ${lesson.id}\n\nWhat is wrong, and where does it say so?\n\n` })}`;

const narrow = () => !matchMedia('(min-width: 900px)').matches;

function Entry({ lesson, source, open, fact, onTap }: { lesson: Lesson; source: Source; open: boolean; fact: string | undefined; onTap(): void }) {
  const shown = fact ? source.evidence.filter((one) => one.id === fact) : source.evidence;
  const places = [...new Set(shown.map((one) => one.where).filter(Boolean))];
  const quotes = shown.map((one) => one.quote).filter(Boolean);
  const link = shown.find((one) => one.link)?.link ?? source.link;
  const pmc = pmcUrl(source.pmc);
  return (
    <li class="work" id={`source-${source.number}`} data-open={open}>
      <h2>
        <button type="button" aria-expanded={open} onClick={onTap}>
          <span class="work-number">{source.number}</span>
          <span>
            {source.title}
            <span class="work-by soft">{[byline(source), published(source)].filter(Boolean).join('. ')}</span>
          </span>
        </button>
      </h2>
      <div class="work-more">
        <ul class="work-facts">
          {source.evidence.map((one) => (
            <li>
              <Inline blocks={one.says} />
            </li>
          ))}
        </ul>
        <dl class="record">
          {places.length > 0 && (
            <div>
              <dt>Where</dt>
              <dd>
                {places.map((where) => (
                  <p>{where}</p>
                ))}
              </dd>
            </div>
          )}
          {quotes.length > 0 && (
            <div>
              <dt>It says</dt>
              <dd>
                {quotes.map((words) => (
                  <p>“{words}”</p>
                ))}
              </dd>
            </div>
          )}
          <div>
            <dt>Licence</dt>
            <dd>
              <Licence id={source.licence} />
              {licence(source.licence).open && !/NC/.test(source.licence!) && ', open'}
            </dd>
          </div>
          {source.checked_on && (
            <div>
              <dt>Checked</dt>
              <dd>{sayDate(source.checked_on, '')}</dd>
            </div>
          )}
        </dl>
        <p class="work-links">
          {link && (
            <a class="link" href={link} target="_blank" rel="noopener">
              Open the original <Icon name="open-outside" size={22} />
              <span class="hidden">, in a new tab</span>
            </a>
          )}
          {pmc && (
            <a class="link" href={pmc} target="_blank" rel="noopener">
              Read on PubMed Central <Icon name="open-outside" size={22} />
              <span class="hidden">, in a new tab</span>
            </a>
          )}
          <CopyCitation work={source} />
          <Keep words item={{ kind: 'source', lesson: lesson.id, ref: source.id, words: source.title }} />
        </p>
      </div>
    </li>
  );
}

export default function LessonSources({ data: { lesson } }: { data: Data }) {
  const [picked, pick] = useState<{ source: number; fact?: string } | null>(null);
  const asked = Number(/^source-(\d+)$/.exec(place.value)?.[1]);
  const { source: open, fact } = picked ?? { source: lesson.sources.some((one) => one.number === asked) ? asked : (lesson.sources[0]?.number ?? 0), fact: undefined };
  const changed = lesson.sources.filter((one) => one.adapted);
  const works = lesson.sources.length;
  return (
    <>
      <div class="sky first">
        <div class="wrap above page-top">
          <a class="link way-back" href={to.lesson(lesson.id)}>
            <Icon name="back" />
            {lesson.title}
          </a>
          <h1 class="page-title">What this lesson stands on</h1>
          <p class="lead soft">
            Every fact in the lesson comes from {works === 1 ? 'one work' : `one of ${small(works)} works`}.<span class="only-wide"> Pick a fact to see the work behind it.</span>
          </p>
        </div>
        <div class="horizon" />
      </div>

      <div class="wrap stands-on">
        <ul class="facts only-wide">
          {lesson.sources.flatMap((source) =>
            source.evidence.map((one) => (
              <li>
                <button type="button" class="fact" data-on={source.number === open} aria-pressed={one.id === fact} onClick={() => pick({ source: source.number, fact: one.id })}>
                  <span>
                    <Inline blocks={one.says} />
                  </span>
                  <span class="fact-number">
                    <span class="hidden">Source </span>
                    {source.number}
                  </span>
                </button>
              </li>
            )),
          )}
        </ul>
        <div class="works">
          <div class="work-numbers only-wide" role="group" aria-label="The works">
            {lesson.sources.map(({ number, title }) => (
              <button type="button" aria-pressed={number === open} aria-label={`${number}, ${title}`} onClick={() => pick({ source: number })}>
                {number}
              </button>
            ))}
          </div>
          <ol>
            {lesson.sources.map((source) => (
              <Entry key={source.number} lesson={lesson} source={source} open={source.number === open} fact={source.number === open ? fact : undefined} onTap={() => pick({ source: source.number === open && narrow() ? 0 : source.number })} />
            ))}
          </ol>
        </div>
      </div>

      <div class="wrap">
        <div class="line made">
          {changed.length > 0 && (
            <section>
              <h2 class="title">What we changed</h2>
              {changed.map(({ number, title, adapted }) => (
                <p>
                  {changed.length > 1 || adapted!.parts ? `From “${title}” (${number})${adapted!.parts ? ` we used ${adapted!.parts}` : ''}. ` : ''}
                  {adapted!.changes && capital(adapted!.changes)}
                  {adapted!.credit_line && ` ${adapted!.credit_line}`}
                </p>
              ))}
            </section>
          )}
          <section>
            <h2 class="title">Who made it</h2>
            <p>
              {MADE[lesson.written_by] ?? MADE.ai} {rights(lesson.licence)} <Licence id={lesson.licence} />.
            </p>
            {!IN_APP && (
              <a class="button quiet" href={report(lesson)} target="_blank" rel="noopener">
                Report a mistake
                <span class="hidden"> on GitHub, in a new tab</span>
              </a>
            )}
          </section>
        </div>
        {lesson.credit_lines.length > 0 && (
          <div class="credits">
            {lesson.credit_lines.map((line) => (
              <p>{line}</p>
            ))}
          </div>
        )}
      </div>
    </>
  );
}

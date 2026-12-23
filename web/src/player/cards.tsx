/** What a number or a word with a dotted line opens. */
import type { Lesson, Source } from '../lib/content';
import { to } from '../lib/routes';
import { byline, licence, published } from '../lib/works';
import { Sheet } from '../parts/sheet';
import { Words } from '../parts/words';
import { Keep } from './keep';

export type Open = { term: string } | { source: number; evidence: string[] };

/** The name of a licence, with a link to its words when it has one. */
export const Licence = ({ id }: { id: string | undefined }) => {
  const { name, link } = licence(id);
  return link ? <a href={link}>{name}</a> : <>{name}</>;
};

function TermCard({ lesson, id, onClose }: { lesson: Lesson; id: string; onClose(): void }) {
  const { term, means } = lesson.terms[id]!;
  return (
    <Sheet side title={term} onClose={onClose} action={<Keep item={{ kind: 'word', lesson: lesson.id, ref: id, words: term }} />}>
      <div class="card-text">
        <Words blocks={means} />
      </div>
    </Sheet>
  );
}

function SourceCard({ lesson, source, evidence, onClose }: { lesson: Lesson; source: Source; evidence: string[]; onClose(): void }) {
  const facts = source.evidence.filter((one) => evidence.includes(one.id));
  const places = [...new Set(facts.map((fact) => fact.where).filter(Boolean))];
  const link = facts.find((fact) => fact.link)?.link ?? source.link;
  return (
    <Sheet side title={source.title} onClose={onClose} action={<Keep item={{ kind: 'source', lesson: lesson.id, ref: source.id, words: source.title }} />}>
      <div class="card-text">
        <p>{[byline(source), published(source)].filter(Boolean).join('. ')}</p>
        {places.length > 0 && <p class="soft">{places.join('. ')}</p>}
        <p class="soft">
          <Licence id={source.licence} />
        </p>
        <p class="card-links">
          {link && (
            <a class="link" href={link} target="_blank" rel="noopener">
              Open the original<span class="hidden"> in a new tab</span>
            </a>
          )}
          <a class="link" href={`${to.sources(lesson.id)}#source-${source.number}`}>
            All sources of this lesson
          </a>
        </p>
      </div>
    </Sheet>
  );
}

export function Card({ open, lesson, onClose }: { open: Open; lesson: Lesson; onClose(): void }) {
  if ('term' in open) return lesson.terms[open.term] ? <TermCard lesson={lesson} id={open.term} onClose={onClose} /> : null;
  const source = lesson.sources.find((one) => one.number === open.source);
  return source ? <SourceCard lesson={lesson} source={source} evidence={open.evidence} onClose={onClose} /> : null;
}

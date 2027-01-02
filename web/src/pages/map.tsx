/** The map of a subject: one chapter with its ideas, and the way to all others. */
import { useEffect, useState } from 'preact/hooks';
import { Missing, type Get } from '../app/data';
import { open, place, shelf, step } from '../app/router';
import { clock, ready, state } from '../app/store';
import { animalWords, buttonWords, stateWords } from '../lib/chapter';
import type { ChapterMap, MapLesson, Neighbour, Subject, ToolView, Unit } from '../lib/content';
import { isReady, LEVEL_NAMES, LEVELS, subjectOf, sunsOf } from '../lib/content';
import { chapter as numbersOf, lessonState, nextLesson } from '../lib/learn';
import { to } from '../lib/routes';
import { count } from '../lib/text';
import { Animal } from '../parts/animal';
import { ChapterPicture } from '../parts/chapter-map';
import { Icon } from '../parts/icon';
import { Sheet } from '../parts/sheet';
import { Sign } from '../parts/sign';
import { Story } from '../parts/story';
import { Suns } from '../parts/suns';
import { useWide } from '../parts/wide';

interface Data {
  subject: Subject;
  chapter: ChapterMap | null;
}

/** The chapter to show when the address names none: the one to go on with, or where somebody was last. */
function chapterFor(subject: Pick<Subject, 'id' | 'units'>): Unit | undefined {
  const next = nextLesson(state.peek(), [subject], Date.now());
  const seen = (unit: Unit) => Math.max(0, ...sunsOf(unit).map((lesson) => state.peek().lessons[lesson.id]?.seen ?? 0));
  return subject.units.find((unit) => unit.id === next?.unit) ?? [...subject.units].sort((a, b) => seen(b) - seen(a))[0];
}

export async function load({ params, get }: { params: Record<string, string>; get: Get }): Promise<Data> {
  const subject = await get<Subject>(`subjects/${params.subject}`);
  const unit = params.unit ? subject.units.find((one) => one.id === params.unit) : chapterFor(subject);
  if (params.unit && !unit) throw new Missing(params.unit);
  return { subject, chapter: unit ? await get<ChapterMap>(`chapters/${subject.id}/${unit.id}`) : null };
}

/** Search engines only get what somebody can start: a chapter that is still a plan would disappoint whoever comes for it. */
const begun = (units: Pick<Unit, 'lessons' | 'checkpoint'>[]) => units.some((unit) => sunsOf(unit).some(isReady));

export const head = ({ subject, chapter }: Data, params: Record<string, string>) =>
  params.unit && chapter
    ? { title: `${chapter.title}, ${subject.title} - Nemwer`, about: `${chapter.question} ${chapter.summary}`, listed: begun(subject.units.filter((unit) => unit.id === params.unit)) }
    : { title: `${subject.title} - Nemwer`, about: subject.line, listed: begun(subject.units) };

const slug = (lesson: string) => lesson.split('/')[1]!;

function Neighbours({ all, home }: { all: Neighbour[]; home: string }) {
  const title = (id: string) => shelf.value?.subjects.find((one) => one.id === id)?.title;
  return (
    <>
      {all.map((one, n) => {
        const subject = one.lesson && subjectOf(one.lesson);
        const words = subject && subject !== home ? `${one.title} (${title(subject)})` : one.title;
        return (
          <>
            {n > 0 && ', '}
            {one.lesson ? <a href={`${to.map(subject!, one.unit)}#${slug(one.lesson)}`}>{words}</a> : words}
          </>
        );
      })}
    </>
  );
}

/** What there is to say about one idea, and the button that opens it. */
function About({ lesson, chapter, next }: { lesson: MapLesson; chapter: ChapterMap; next: Unit | undefined }) {
  const now = lessonState(state.value, lesson, clock.value);
  const checkpoint = lesson.id === chapter.checkpoint?.id;
  const button = buttonWords(now);
  const learned = ['known', 'sinking', 'mastered'].includes(now);
  return (
    <div class="about">
      <p class="small soft">
        {checkpoint ? 'Checkpoint of this chapter. ' : ''}
        {stateWords(state.value, lesson.id, now, clock.value)}
      </p>
      <p>{lesson.goal}</p>
      <dl>
        {lesson.minutes && (
          <>
            <dt>Takes</dt>
            <dd>{count(lesson.minutes, 'minute')}</dd>
          </>
        )}
        <dt>Builds on</dt>
        <dd>
          {checkpoint ? (
            chapter.lessons.length === 1 ? 'The idea of this chapter' : `All ${chapter.lessons.length} ideas of this chapter`
          ) : lesson.builds_on.length ? (
            <Neighbours all={lesson.builds_on} home={chapter.subject} />
          ) : (
            'Nothing. You can start here.'
          )}
        </dd>
        {(checkpoint ? next !== undefined : lesson.leads_to.length > 0) && (
          <>
            <dt>Leads to</dt>
            <dd>{checkpoint ? <a href={to.map(chapter.subject, next!.id)}>{next!.title}</a> : <Neighbours all={lesson.leads_to} home={chapter.subject} />}</dd>
          </>
        )}
      </dl>
      {now === 'sinking' && (
        <a class="button" href="/review">
          Lift it in a short review
        </a>
      )}
      {button && (
        <a class={`button ${now === 'sinking' ? 'bare' : ''}`} href={to.lesson(lesson.id)}>
          {button}
        </a>
      )}
      {button && !learned && !checkpoint && (
        <a class="button bare" href={`${to.lesson(lesson.id)}?known`}>
          I already know this
        </a>
      )}
    </div>
  );
}

/** Tools of other scientists that show an idea of this chapter, each on its own site. */
function Tools({ all }: { all: ToolView[] }) {
  return (
    <section class="wrap section map-tools">
      <h2 class="title">Try it yourself</h2>
      <p class="soft">Free tools by other scientists. Each opens on its own site.</p>
      <ul class="grid">
        {all.map(({ tool, ...view }) => (
          <li class="line">
            <h3>
              <a href={view.link} target="_blank" rel="noopener">
                {view.title} <Icon name="open-outside" size={20} />
              </a>
            </h3>
            <p>{view.try}</p>
            <p class="small soft">
              {tool.title} by {tool.made_by},{' '}
              <a href={tool.code} target="_blank" rel="noopener">
                {tool.licence}
              </a>
              {view.large_screen && '. Best on a large screen.'}
            </p>
          </li>
        ))}
      </ul>
    </section>
  );
}

function Nothing({ subject }: { subject: Subject }) {
  const start = shelf.value?.start;
  return (
    <div class="sky first nothing-yet">
      <div class="wrap above">
        <a class="link way-back" href="/subjects">
          <Icon name="back" size={20} /> All subjects
        </a>
        <h1 class="page-title nothing-title">
          <Sign subject={subject.id} size={64} begun={false} />
          {subject.title}
        </h1>
        <p class="lead">{subject.line}</p>
        <p class="lead soft">Its first chapters are being written now. As in every subject, each fact will show where it comes from.</p>
        {start && (
          <p>
            <a class="button" href={to.lesson(start.lesson.id)}>
              Until then: {start.lesson.title}
            </a>
          </p>
        )}
      </div>
      <div class="horizon" />
    </div>
  );
}

export default function MapPage({ data: { subject, chapter }, params }: { data: Data; params: Record<string, string> }) {
  const wide = useWide();
  const [story, tell] = useState(false);

  // somebody who has learned here before goes on in the chapter where they are
  useEffect(() => {
    if (!ready.value || params.unit || !chapter) return;
    const mine = chapterFor(subject);
    if (mine && mine.id !== chapter.id) void open(to.map(subject.id, mine.id), { replace: true });
  }, [ready.value]);

  if (!chapter) return <Nothing subject={subject} />;

  const suns = sunsOf(chapter);
  const now = numbersOf(state.value, chapter, clock.value);
  const stateOf = (lesson: MapLesson) => lessonState(state.value, lesson, clock.value);
  const named = suns.find((lesson) => slug(lesson.id) === place.value);
  const best = (['half', 'ready', 'sinking', 'new'] as const).flatMap((wanted) => suns.find((lesson) => stateOf(lesson) === wanted) ?? [])[0];
  const chosen = named ?? best ?? suns[0]!;

  const after = subject.units[subject.units.findIndex((unit) => unit.id === chapter.id) + 1];
  const levels = LEVELS.flatMap((level) => {
    const units = subject.units.filter((unit) => unit.level === level);
    return units.length ? [{ level, units, first: chapterFor({ id: subject.id, units })! }] : [];
  });
  const here = subject.units.filter((unit) => unit.level === chapter.level);
  const [known, coming] = animalWords({ ...now, ready: chapter.lessons.filter(isReady).length, checkpoint: chapter.checkpoint?.state, called: chapter.animal.called });

  return (
    <>
      <div class="sky first map-head">
        <div class="wrap above map-top">
          <div class="map-title">
            <a class="round only-narrow" href="/subjects" aria-label="All subjects">
              <Icon name="back" />
            </a>
            <Sign subject={subject.id} size={58} begun={now.begun || subject.units.some((unit) => sunsOf(unit).some((lesson) => state.value.lessons[lesson.id]))} />
            <h1>{subject.title}</h1>
          </div>
          {levels.length > 1 && (
            <nav class="pills levels" aria-label="Level">
              {levels.map(({ level, first }) => (
                <a class="pill" href={to.map(subject.id, first.id)} aria-current={level === chapter.level ? 'true' : undefined}>
                  {LEVEL_NAMES[level]}
                </a>
              ))}
            </nav>
          )}
        </div>
      </div>

      <div class="sky map-sky">
        <div class="wrap map-row">
          <div class="map-words">
            <h2>{chapter.title}</h2>
            <p class="soft">{chapter.question}</p>
          </div>
          <div class="map-side">
            <div class="map-animal wait">
              <Animal animal={chapter.animal} now={now} />
              <div>
                <p>
                  <strong>{known}</strong> <span class="soft">{coming}</span>
                </p>
                <button type="button" class="link" onClick={() => tell(true)}>
                  Why {chapter.animal.called}?
                </button>
              </div>
            </div>
            <section class="map-card only-wide wait" aria-live="polite">
              <h2>{chosen.title}</h2>
              <About lesson={chosen} chapter={chapter} next={after} />
            </section>
          </div>
          <ChapterPicture chapter={chapter} chosen={chosen.id} wide={wide} onChoose={(lesson) => step(slug(lesson.id), { replace: true })} />
        </div>
      </div>

      {chapter.tools && <Tools all={chapter.tools} />}

      {here.length > 1 && (
        <section class="wrap section">
          <h2 class="title">{levels.length > 1 ? `All chapters in ${LEVEL_NAMES[chapter.level]}` : 'All chapters'}</h2>
          <ol class="grid map-chapters">
            {here.map((unit) => (
              <li class="line">
                <a class="chapter-row" href={to.map(subject.id, unit.id)} aria-current={unit.id === chapter.id ? 'true' : undefined}>
                  <span>
                    <strong>{unit.title}</strong>
                    <Suns chapter={numbersOf(state.value, unit, clock.value)} />
                  </span>
                </a>
              </li>
            ))}
          </ol>
        </section>
      )}
      {subject.units.length < 4 && (
        <p class="wrap section soft">
          This is only the beginning. More chapters are being written, up to the level of specialists.
        </p>
      )}

      {!wide && named && (
        <Sheet title={named.title} onClose={() => step('', { replace: true })}>
          <About lesson={named} chapter={chapter} next={after} />
        </Sheet>
      )}
      {story && <Story chapter={chapter} now={now} onClose={() => tell(false)} />}
    </>
  );
}

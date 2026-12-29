/** The reviews: the sky with every idea, and the questions that lift the sinking ones. */
import { useEffect, useLayoutEffect, useMemo, useRef, useState } from 'preact/hooks';
import { begunSubjects, isThere, loadBegun, lose, next, sinking } from '../app/learner';
import { place, query, shelf, step } from '../app/router';
import { act, change, clock, ready, state } from '../app/store';
import { subjectOf, sunsOf } from '../lib/content';
import { cardFor } from '../lib/kept';
import { clearMixUp, coming, review, undoReview, type Due } from '../lib/learn';
import { GRADES, type Grade } from '../lib/memory';
import { sayWhen } from '../lib/day';
import { againWords, downWords, practice, progress, round, skyWords } from '../lib/round';
import { to } from '../lib/routes';
import { skyOf, type Idea } from '../lib/sky';
import type { State } from '../lib/state';
import { capital, count, plain, small } from '../lib/text';
import { Icon, Sun } from '../parts/icon';
import { useWide } from '../parts/wide';
import { Keep } from '../player/keep';
import { useTime } from '../player/time';
import { useLessons } from '../review/lessons';
import { Recall } from '../review/recall';
import { Sky, type Named } from '../review/sky';

const CARDS = 'cards';
export const frame = () => (place.value === CARDS ? 'head' : 'menu');
export const head = () => ({ title: 'Review - Nemwer', about: 'Your ideas as suns in the sky, and the questions that lift them again.', listed: false });

/** One go. It keeps what it began with, so that nothing jumps while somebody answers. */
interface Sitting {
  cards: Due[];
  start: Idea[];
  /** Two ideas to tell apart, instead of the ones that are sinking. */
  pair: [string, string] | null;
}

const ID = /^[a-z0-9-]+\/[a-z0-9-]+$/;
function pairIn(search: string): [string, string] | null {
  const ideas = new URLSearchParams(search).getAll('apart');
  return ideas.length === 2 && ideas.every((id) => ID.test(id)) ? [ideas[0]!, ideas[1]!] : null;
}

function sit(now: State, at: number, pair: [string, string] | null): Sitting {
  const cards = pair ? practice(now, pair) : round(sinking.peek().cards);
  return { cards: cards.filter(isThere), start: skyOf(now, at), pair };
}

const calm = () => state.peek().settings.still || matchMedia('(prefers-reduced-motion: reduce)').matches;
const fallback = (id: string) => capital((id.split('/')[1] ?? id).replaceAll('-', ' '));

export default function Review() {
  useEffect(loadBegun, []);
  const wide = useWide(760);
  const [sitting, setSitting] = useState<Sitting | null>(null);
  const [at, setAt] = useState(0);
  const [shown, setShown] = useState(false);
  const [grade, setGrade] = useState<Grade | null>(null);
  const [grades, setGrades] = useState<Record<string, Grade>>({});
  const [undo, setUndo] = useState<{ at: number; state: State } | null>(null);
  const [touched, setTouched] = useState<string | null>(null);
  const timer = useRef(0);

  const begin = () => {
    clock.value = Date.now();
    setSitting(sit(state.peek(), clock.peek(), pairIn(query.peek())));
    setAt(0);
    setShown(false);
    setGrade(null);
    setGrades({});
    setUndo(null);
  };
  // before the page is painted, or the words for an empty sky would flash up
  useLayoutEffect(() => {
    if (ready.value) begin();
  }, [ready.value]);
  useEffect(() => () => clearTimeout(timer.current), []);

  const cards = sitting?.cards ?? [];
  const over = sitting !== null && at >= cards.length;
  // a forgotten question comes back after ten minutes, also when the page stays open
  useEffect(() => {
    if (!over) return;
    const tick = setInterval(() => (clock.value = Date.now()), 30_000);
    return () => clearInterval(tick);
  }, [over]);

  const names = useMemo(() => {
    const all = new Map<string, Named>();
    const title = (id: string) => shelf.value?.subjects.find((one) => one.id === id)?.title ?? fallback(`/${id}`);
    for (const subject of begunSubjects.value ?? []) for (const lesson of subject.units.flatMap(sunsOf)) all.set(lesson.id, { title: lesson.title, subject: subject.title });
    return (id: string): Named => all.get(id) ?? { title: fallback(id), subject: title(subjectOf(id)) };
  }, [begunSubjects.value, shelf.value]);

  const ideas = skyOf(state.value, clock.value);
  const low = ideas.filter(({ days }) => days === 0);
  const { lessons, again } = useLessons([...new Set(cards.map(({ lesson }) => lesson))]);
  const card = cards[at];
  const lesson = card && lessons[card.lesson];
  const question = card && lesson ? cardFor(card.key, state.value.kept, lesson) : null;
  const lost = card !== undefined && (!isThere(card) || (lesson && !question));
  useEffect(() => {
    if (!lost) return;
    lose(card.key);
    setSitting((old) => old && { ...old, cards: old.cards.filter(({ key }) => key !== card.key) });
  }, [lost, card?.key]);

  // the way back can lead to a round that is over
  const none = sitting !== null && !cards.length && place.value === CARDS;
  useEffect(() => {
    if (none) step('', { replace: true });
  }, [none]);

  const open = !over && card !== undefined && (wide || place.value === CARDS);
  useTime(open ? 'cards' : null);

  const onGrade = (given: Grade) => {
    if (!card || grade) return;
    const gradedAt = Date.now();
    setUndo({ at, state: state.value });
    clock.value = gradedAt;
    change((now) => review(now, card.key, given, gradedAt));
    setGrade(given);
    setGrades((all) => ({ ...all, [card.key]: given }));
    timer.current = window.setTimeout(
      () => {
        setAt((n) => n + 1);
        setShown(false);
        setGrade(null);
      },
      calm() ? 500 : 1100,
    );
  };
  const onUndo = () => {
    if (!undo) return;
    clearTimeout(timer.current);
    act((now) => undoReview(now, undo.state, cards[undo.at]!.key));
    setAt(undo.at);
    setShown(true);
    setGrade(null);
    setUndo(null);
  };

  const keyRef = useRef({ open: false, lesson: null as unknown, question: null as unknown, shown: false, grade: null as Grade | null, onGrade, setShown });
  useLayoutEffect(() => {
    const onKey = (event: KeyboardEvent) => {
      const current = keyRef.current;
      if (!current.open || !current.lesson || !current.question) return;
      if (event.defaultPrevented || event.metaKey || event.ctrlKey || event.altKey) return;
      if (document.querySelector('dialog[open]')) return;
      const target = event.target;
      if (target instanceof HTMLElement && (target.isContentEditable || /^(INPUT|TEXTAREA|SELECT)$/.test(target.tagName))) return;
      if (current.shown) {
        if (current.grade) return;
        const wanted = GRADES[Number(event.key) - 1];
        if (!wanted) return;
        event.preventDefault();
        current.onGrade(wanted);
        return;
      }
      if (event.key === ' ' || event.key === 'Enter') {
        if (target instanceof HTMLElement && target.closest('button, a, summary, [role="button"]')) return;
        event.preventDefault();
        current.setShown(true);
      }
    };
    addEventListener('keydown', onKey);
    return () => removeEventListener('keydown', onKey);
  }, []);
  keyRef.current = { open, lesson, question, shown, grade, onGrade, setShown };

  // two ideas that somebody could tell apart each time are no longer mixed up
  const apart = over && sitting!.pair !== null && cards.length > 0 && !Object.values(grades).includes('forgot');
  useEffect(() => {
    if (apart) act((now) => clearMixUp(now, ...sitting!.pair!, Date.now()));
  }, [apart]);

  if (!sitting || !ideas.length) return <Nothing />;

  const memory = card && coming(state.value).find(({ key }) => key === card.key)?.memory;
  const lifted = progress(state.value, cards, clock.value);
  const raised = [...new Set(cards.map(({ lesson: id }) => id))].filter((id) => ideas.some((idea) => idea.id === id && idea.days > 0));
  const more = sinking.value.cards;
  const waiting = cards.flatMap(({ key }) => (grades[key] === 'forgot' ? (coming(state.value).find((one) => one.key === key)?.memory.due ?? []) : [])).filter((due) => due > clock.value);
  const nextDown = downWords(ideas.map(({ id, days }) => ({ title: names(id).title, days })));
  const title = sitting.pair ? (over ? (apart ? 'You can tell them apart' : 'Still close to each other') : 'Two ideas, side by side') : skyWords(low.length, over && cards.length > 0);
  const number = `Card ${Math.min(at + 1, cards.length)} of ${cards.length}`;
  const waits = begunSubjects.value ? '' : 'waits';

  const top = (
    <>
      {undo && (
        <button type="button" class="link" onClick={onUndo}>
          <Icon name="undo" /> Undo
        </button>
      )}
      {!over && <p class="review-count">{number}</p>}
      {question && !over && !card!.key.startsWith('kept:') && <Keep item={{ kind: 'question', lesson: card!.lesson, ref: card!.key.split('#')[1]!, words: plain(question.ask) }} />}
    </>
  );

  const recall =
    card && lesson && question && memory ? (
      <Recall
        key={card.key}
        question={question}
        lesson={lesson}
        memory={undo && grade ? (coming(undo.state).find(({ key }) => key === card.key)?.memory ?? memory) : memory}
        now={clock.value}
        title={names(card.lesson).title}
        shown={shown}
        grade={grade}
        first={at === 0 && !undo && wide}
        onShow={() => setShown(true)}
        onGrade={onGrade}
      />
    ) : lesson === null ? (
      <div class="review-end">
        <p>This card can’t be loaded. Are you offline?</p>
        <button type="button" class="button wide" onClick={again}>
          Try again
        </button>
      </div>
    ) : null;

  const end = (
    <div class="review-end">
      <p>
        {[
          sitting.pair ? (apart ? 'Both came to you without mixing them up.' : 'Give them another minute some other day. They wait with your hints.') : raised.length > 1 ? 'Each one now comes back on the day you see above.' : raised.length ? 'It now comes back on the day you see above.' : '',
          againWords(waiting, clock.value),
          sitting.pair || more.length ? '' : nextDown,
        ]
          .filter(Boolean)
          .join(' ')}
      </p>
      <Ways more={sitting.pair ? 0 : round(more).length} pair={sitting.pair !== null} onMore={begin} />
    </div>
  );

  if (wide) {
    return (
      <>
        <div class={`sky review-sky ${waits}`}>
          <div class="wrap above">
            <div class="review-top">
              <h1>{title}</h1>
              {top}
            </div>
            <Sky ideas={ideas} start={sitting.start} lifted={lifted} names={names} chosen={over ? null : (card?.lesson ?? null)} narrow={false} />
          </div>
          <div class="review-ground" />
        </div>
        <div class="wrap review-below">{over ? end : recall}</div>
      </>
    );
  }

  if (place.value === CARDS && cards.length > 0) {
    return (
      <div class="cards" data-grade={grade ?? (over ? 'easy' : 'none')}>
        <h1 class="hidden">Review</h1>
        <div class="cards-sky" aria-hidden="true">
          <i class="cards-sun nw-sun" />
          <span class="review-ground" />
          <i class="cards-ring" />
        </div>
        <div class="cards-top">
          <a class="round" href={`/review${query.value}`} aria-label="Back to the sky">
            <Icon name="close" />
          </a>
          <span class="cards-top-end">{top}</span>
        </div>
        {over ? (
          <div class="review-end">
            <h2>{sitting.pair ? title : raised.length ? `${capital(small(raised.length))} ${raised.length === 1 ? 'sun is' : 'suns are'} back up` : 'Not up yet'}</h2>
            <ul>
              {raised.map((id) => (
                <li>
                  <Sun state="known" size={30} /> {names(id).title}
                </li>
              ))}
            </ul>
            <p class="soft">{[againWords(waiting, clock.value), more.length ? '' : nextDown].filter(Boolean).join(' ')}</p>
            <Ways more={sitting.pair ? 0 : round(more).length} pair={sitting.pair !== null} onMore={begin} />
          </div>
        ) : (
          recall
        )}
      </div>
    );
  }

  const chosen = ideas.find(({ id }) => id === touched) ?? ideas[0]!;
  const about = names(chosen.id);
  const waitingCards = cards.length - at;
  return (
    <>
      <div class={`sky review-sky ${waits}`}>
        <div class="wrap above">
          <div class="review-top">
            <h1>{title}</h1>
          </div>
          <Sky ideas={ideas} start={sitting.start} lifted={lifted} names={names} chosen={chosen.id} onChoose={setTouched} narrow />
        </div>
        <div class="review-ground" />
      </div>
      <div class="wrap review-below">
        <p aria-live="polite">
          <strong>{about.title}</strong>
          <span class="soft">
            {about.subject}, comes back {sayWhen(chosen.days)}
          </span>
        </p>
        <p class="soft small">Each sun is an idea you know. When one touches the horizon, a short review lifts it again. Late? It only sinks a little more.</p>
        {waitingCards > 0 ? (
          <button type="button" class="button" onClick={() => step(CARDS)}>
            {sitting.pair ? 'Tell them apart' : low.length === 1 ? 'Lift it' : 'Lift them'}, {count(waitingCards, 'card')}
          </button>
        ) : (
          <Ways more={round(more).length} pair={false} onMore={begin} />
        )}
      </div>
    </>
  );
}

/** Where to go from here. */
function Ways({ more, pair, onMore }: { more: number; pair: boolean; onMore(): void }) {
  if (more > 0) {
    return (
      <div class="review-ways">
        <button type="button" class="button wide" onClick={onMore}>
          Go on, {count(more, 'more card')}
        </button>
        <a class="button bare" href="/today">
          That is enough for today
        </a>
      </div>
    );
  }
  return (
    <div class="review-ways">
      <a class="button wide" href={pair ? to.profile('hints') : '/today'}>
        {pair ? 'Back to your hints' : 'Back to today'}
      </a>
    </div>
  );
}

/** For somebody whose sky is still empty. The server draws this page, too. */
function Nothing() {
  const lesson = next.value;
  return (
    <>
      <div class="sky review-sky">
        <div class="wrap above wait">
          <div class="review-top">
            <h1>Your sky is still empty</h1>
          </div>
          <Sky ideas={[]} start={[]} lifted={{}} names={() => ({ title: '', subject: '' })} chosen={null} narrow={false} />
        </div>
        <div class="review-ground" />
      </div>
      <div class="wrap review-below">
        <div class="review-end wait">
          <p>Every idea you learn becomes a sun here. When one touches the horizon, a short review lifts it again. Late? It only sinks a little more.</p>
          <div class="review-ways">
            <a class="button wide" href={lesson ? to.lesson(lesson.lesson.id) : '/subjects'}>
              Learn your first idea
            </a>
          </div>
        </div>
      </div>
    </>
  );
}

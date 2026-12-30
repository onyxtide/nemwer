/** Plays a lesson, step by step. The address holds the step, so the way back leads to the one before. */
import { useLayoutEffect, useMemo, useRef, useState } from 'preact/hooks';
import { day } from '../app/learner';
import { open, place, step as goTo } from '../app/router';
import { act, change, clock, ready, state } from '../app/store';
import type { Lesson, Step } from '../lib/content';
import type { Draft } from '../lib/exercise';
import { answered, chapter, finish, hinted, isLearned, moveTo } from '../lib/learn';
import { again, answerTo, attempt, DONE, kindOf, knewIt, openHint, put, startAt, type Attempt } from '../lib/play';
import { to } from '../lib/routes';
import { CardsHere, type Cards } from '../parts/words';
import { Aloud } from './aloud';
import { Bar } from './bar';
import { Card, type Open } from './cards';
import { Done, NotYet, type Before } from './done';
import { type Held, holdFocus, passFocus } from './focus';
import { Foot } from './foot';
import { LessonHere } from './here';
import { Keep } from './keep';
import { shapeOf, StepView } from './step';
import { Strip, type News } from './strip';
import { useTime } from './time';

const calm = () => state.peek().settings.still || matchMedia('(prefers-reduced-motion: reduce)').matches;

/** `known` asks only the questions, for somebody who says that they know it all already. */
export function Player({ lesson, known }: { lesson: Lesson; known: boolean }) {
  const steps = useMemo<Step[]>(() => (known ? lesson.steps.filter((step) => step.exercise && !step.challenge) : lesson.steps), [lesson, known]);
  const unit = lesson.chapter;
  const out = to.map(lesson.subject.id, unit.id);

  const [attempts, setAttempts] = useState<Record<string, Attempt>>({});
  const seeds = useRef<Record<string, number>>({});
  const [before, setBefore] = useState<Before | null>(null);
  const [missed, setMissed] = useState(false);
  const [news, setNews] = useState<News | null>(null);
  const [card, setCard] = useState<Open | null>(null);

  const record = ready.value && !known ? state.value.lessons[lesson.id] : undefined;
  const ended = place.value === DONE && (before || missed) ? steps.length : startAt(steps, place.value, record);
  const at = Math.min(ended, steps.length - 1);
  const over = ended === steps.length;
  const step = steps[at]!;
  const { exercise } = step;

  // The first drawing is the same one that the server made. Later ones mix the pieces in a new way each time.
  const seed = (seeds.current[step.id] ??= ready.value ? Math.floor(Math.random() * 1e9) : 0);
  const now = exercise ? (attempts[step.id] ?? attempt(exercise, seed)) : null;
  const update = (next: Attempt) => setAttempts((all) => ({ ...all, [step.id]: next }));

  const heading = useRef<HTMLHeadingElement>(null);
  const question = useRef<HTMLHeadingElement>(null);
  const foot = useRef<HTMLElement>(null);
  const main = useRef<HTMLButtonElement>(null);

  useTime(over ? DONE : step.id);

  // the address names the step from the start, so that the way back works
  useLayoutEffect(() => {
    if (!ready.value || place.peek()) return;
    if (at > 0) setNews({ kind: 'left' });
    goTo(step.id, { replace: true });
  }, [ready.value]);

  const shown = useRef('');
  useLayoutEffect(() => {
    const name = over ? DONE : step.id;
    const arrived = shown.current && shown.current !== name;
    shown.current = name;
    if (!arrived) return;
    scrollTo(0, 0);
    heading.current?.focus({ preventScroll: true });
  }, [over, step.id]);

  const result = now?.result;
  const retried = useRef(false);
  useLayoutEffect(() => {
    if (retried.current) question.current?.focus(); // at once, or it takes the first letter from somebody who types quickly
    retried.current = false;
    if (!result) return;
    main.current?.focus({ preventScroll: true });
    // the panel must not hide the answer that it speaks about
    const answer = document.getElementById('exercise')!.getBoundingClientRect();
    const covered = answer.bottom + 12 - (innerHeight - foot.current!.offsetHeight);
    const room = answer.top - 12 - document.querySelector<HTMLElement>('.bar')!.offsetHeight;
    if (covered > 0) scrollBy({ top: Math.min(covered, room), behavior: calm() ? 'auto' : 'smooth' });
  }, [result]);

  const held = useRef<Held | null>(null);
  const answer = (draft: Draft) => {
    held.current = holdFocus(document.getElementById('exercise')!);
    update(put(now!, draft));
  };
  useLayoutEffect(() => {
    passFocus(held.current, document.getElementById('exercise') ?? document.body, main.current);
    held.current = null;
  }, [now?.draft]);

  const go = (name: string) => {
    setNews(null);
    goTo(name);
  };
  const end = () => {
    if (known && !knewIt(steps.map((one) => attempts[one.id]))) {
      setMissed(true);
      return go(DONE);
    }
    if (!before) {
      setBefore({ first: !isLearned(state.value, lesson.id), ideas: day.value.ideas, known: unit ? chapter(state.value, unit, clock.value).known : 0, skipped: known });
      change((now) => finish(now, lesson, Date.now(), known ? 'known' : 'learned'));
    }
    go(DONE);
  };
  const next = () => {
    const following = steps[at + 1];
    if (!following) return end();
    if (!known) change((now) => moveTo(now, lesson.id, at + 1, following.id, Date.now()));
    go(following.id);
  };
  const restart = () => {
    setAttempts({});
    seeds.current = {};
    setBefore(null);
    setMissed(false);
    go(steps[0]!.id);
  };

  const check = () => {
    if (!exercise || !now) return;
    const checked = answerTo(exercise, now);
    update(checked);
    if (!checked.result || known) return;
    const { right, mixes } = checked.result;
    act((all) => answered(all, { lesson: lesson.id, step: step.id, right, hints: checked.hints, challenge: step.challenge, about: step.about, mixes }, Date.now()));
  };
  const hint = () => {
    const opened = openHint(exercise!, now!);
    update(opened);
    if (!known) act((all) => hinted(all, { lesson: lesson.id, step: step.id, hint: opened.hints }, Date.now()));
    if (opened.hints === exercise!.hints?.length) foot.current?.querySelector<HTMLElement>('.hints')?.focus(); // the button is gone
  };
  const hintRef = useRef({ active: false, hint });
  hintRef.current = {
    active: !over && !card && Boolean(exercise && now && !now.result && now.hints < (exercise.hints?.length ?? 0)),
    hint,
  };
  useLayoutEffect(() => {
    const onKey = (event: KeyboardEvent) => {
      if (event.defaultPrevented || event.metaKey || event.ctrlKey || event.altKey || event.shiftKey) return;
      if (event.key !== 'h') return;
      if (!hintRef.current.active) return;
      if (document.querySelector('dialog[open]')) return;
      const target = event.target;
      if (target instanceof HTMLElement && (target.isContentEditable || /^(INPUT|TEXTAREA|SELECT)$/.test(target.tagName))) return;
      event.preventDefault();
      hintRef.current.hint();
    };
    addEventListener('keydown', onKey);
    return () => removeEventListener('keydown', onKey);
  }, []);
  const retry = () => {
    retried.current = true;
    update(again(exercise!, now!));
  };

  const cards = useMemo<Cards>(
    () => ({
      sources: to.sources(lesson.id),
      openTerm: (term) => setCard({ term }),
      openSource: (source, evidence) => setCard({ source, evidence }),
    }),
    [lesson],
  );

  const keepSake = { kind: kindOf(step), lesson: lesson.id, step: step.id, words: step.title };
  return (
    <LessonHere.Provider value={lesson}>
      <CardsHere.Provider value={cards}>
        {over ? (
          missed ? (
            <NotYet lesson={lesson} out={out} heading={heading} right={steps.filter((one) => attempts[one.id]?.tries === 1 && attempts[one.id]!.result?.right).length} count={steps.length} onStart={() => void open(to.lesson(lesson.id))} />
          ) : (
            <Done lesson={lesson} before={before} heading={heading} onAgain={restart} />
          )
        ) : (
          <div class={`lesson lesson-${shapeOf(step)}`}>
            <Bar title={lesson.title} out={out} at={at} count={steps.length} sources={to.sources(lesson.id)}>
              <Aloud key={step.id} step={step} />
              <Keep item={keepSake} onChange={(id, taken) => setNews(taken ? { kind: 'dropped', item: taken } : { kind: 'kept', id })} />
            </Bar>
            <div class="wrap strip-place">{news && <Strip news={news} onStart={() => go(steps[0]!.id)} onClose={() => setNews(null)} />}</div>
            <div class="step-place wait">
              <StepView key={step.id} step={step} now={now} known={known} put={answer} onCheck={check} heading={heading} question={question} />
            </div>
            {lesson.credit_lines.length > 0 && (
              <div class="wrap credits">
                {lesson.credit_lines.map((line) => (
                  <p>{line}</p>
                ))}
              </div>
            )}
            <Foot
              key={`foot ${step.id}`}
              exercise={exercise}
              now={now}
              last={at === steps.length - 1}
              challenge={step.challenge}
              onHint={hint}
              onAgain={retry}
              onNext={next}
              onBack={at > 0 ? () => go(steps[at - 1]!.id) : null}
              box={foot}
              main={main}
            />
          </div>
        )}
        {card && <Card open={card} lesson={lesson} onClose={() => setCard(null)} />}
      </CardsHere.Provider>
    </LessonHere.Provider>
  );
}

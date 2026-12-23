/** One step: a short text, one thing to look at or to move, and at most one question. */
import type { Ref } from 'preact';
import type { Draft } from '../lib/exercise';
import type { Analogy, Step } from '../lib/content';
import type { Attempt } from '../lib/play';
import { Sun } from '../parts/icon';
import { Inline, Words } from '../parts/words';
import { Parts } from './exercises';
import { Visual } from './visual';

/** How a step is laid out on a wide screen. */
export function shapeOf(step: Step): 'ask' | 'meet' | 'like' | 'look' | 'read' {
  if (step.exercise) return 'ask';
  if (step.analogy) return 'like';
  if (step.visual) return step.visual.type === 'model' ? 'meet' : 'look';
  return 'read';
}

const StandsFor = ({ analogy }: { analogy: Analogy }) => (
  <dl class="stands-for">
    {analogy.stands_for.map((row) => (
      <div>
        <dt>
          <Inline blocks={row.here} links />
          <span class="hidden"> stands for</span>
        </dt>
        <dd>
          <Inline blocks={row.means} links />
        </dd>
      </div>
    ))}
  </dl>
);

const Stops = ({ analogy }: { analogy: Analogy }) => (
  <div class="stops">
    <h2>Where the picture stops working</h2>
    <Words blocks={analogy.stops_working} />
  </div>
);

interface Props {
  step: Step;
  now: Attempt | null;
  /** Somebody only shows what they know already, so the text comes second. */
  known: boolean;
  put(draft: Draft): void;
  onCheck(): void;
  heading: Ref<HTMLHeadingElement>;
  question: Ref<HTMLHeadingElement>;
}

export function StepView({ step, now, known, put, onCheck, heading, question }: Props) {
  const { visual, analogy, exercise } = step;
  const submit = (event: Event) => {
    event.preventDefault();
    onCheck();
  };
  const text = (
    <div class="words">
      <Words blocks={step.text} />
    </div>
  );
  return (
    <article class={`step wrap step-${shapeOf(step)}`}>
      <div class="step-tell">
        <div class="step-text">
          {step.challenge && (
            <p class="flag">
              <Sun state="mastered" size={26} /> A challenge, if you like
            </p>
          )}
          <h1 ref={heading} tabIndex={-1}>
            {step.title}
          </h1>
          {known ? (
            <details class="more">
              <summary>Show the text of this step</summary>
              {text}
            </details>
          ) : (
            text
          )}
          {step.unsettled && (
            <p class="flag">
              <Sun state="ready" size={26} /> Scientists do not agree on this yet
            </p>
          )}
        </div>
        {visual && <Visual visual={visual} />}
        {analogy && <StandsFor analogy={analogy} />}
        {analogy && <Stops analogy={analogy} />}
      </div>
      {exercise && now && (
        <form id="exercise" class={`step-ask ask-${exercise.type}`} onSubmit={submit} noValidate>
          <h2 id="question" ref={question} tabIndex={-1}>
            <Inline blocks={exercise.ask} links />
          </h2>
          <Parts exercise={exercise} now={now} put={put} />
          {now.note && (
            <p id="note" class="note" role="alert">
              {now.note}
            </p>
          )}
        </form>
      )}
    </article>
  );
}

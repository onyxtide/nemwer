/** One question of a round: first the question alone, then its answer and the four grades. */
import { useLayoutEffect, useRef, useState } from 'preact/hooks';
import type { Lesson } from '../lib/content';
import { worksIn, type Question } from '../lib/kept';
import { GRADES, type Grade, type Memory } from '../lib/memory';
import { Inline, Words } from '../parts/words';
import { Card, type Open } from '../player/cards';
import { LessonHere } from '../player/here';
import { Visual } from '../player/visual';
import { Grades } from './grades';

interface Props {
  question: Question;
  lesson: Lesson;
  memory: Memory;
  now: number;
  /** Its name stands above the question when the sky doesn't say it. */
  title: string | null;
  shown: boolean;
  grade: Grade | null;
  /** The first question of a page leaves the focus where it is. */
  first: boolean;
  onShow(): void;
  onGrade(grade: Grade): void;
}

export function Recall({ question, lesson, memory, now, title, shown, grade, first, onShow, onGrade }: Props) {
  const heading = useRef<HTMLHeadingElement>(null);
  const answer = useRef<HTMLDivElement>(null);
  const [card, setCard] = useState<Open | null>(null);
  useLayoutEffect(() => {
    if (!first && !shown) heading.current?.focus({ preventScroll: true });
  }, []);
  const was = useRef(shown);
  useLayoutEffect(() => {
    if (shown && !was.current) answer.current?.focus({ preventScroll: true });
    was.current = shown;
  }, [shown]);

  // 1 to 4 work as long as the focus is in this question
  const press = (event: KeyboardEvent) => {
    const wanted = GRADES[Number(event.key) - 1];
    if (!shown || !wanted || card || event.metaKey || event.ctrlKey || event.altKey) return;
    event.preventDefault();
    onGrade(wanted);
  };

  const [start, ...rest] = question.ask;
  const works = worksIn(question.answer);
  return (
    <LessonHere.Provider value={lesson}>
      <section class="recall" aria-labelledby="recall" onKeyDown={press}>
        <div class="recall-words">
          {title && <p class="soft">{title}</p>}
          <h2 id="recall" ref={heading} tabIndex={-1}>
            {start && <Inline blocks={[start]} />}
          </h2>
          {rest.length > 0 && <Words blocks={rest} />}
          {question.visual && <Visual visual={question.visual} />}
          {shown && (
            <div ref={answer} tabIndex={-1} class="recall-answer">
              <span class="hidden">Answer: </span>
              <Words blocks={question.answer} />
              {works.length > 0 && (
                <p class="recall-works">
                  {works.map((work, n) => (
                    <button type="button" class="link" onClick={() => setCard(work)}>
                      Source{works.length > 1 && ` ${n + 1}`}
                    </button>
                  ))}
                </p>
              )}
              {question.note && (
                <p class="recall-note">
                  <strong>Your note</strong> {question.note}
                </p>
              )}
            </div>
          )}
        </div>
        <div class="recall-do">
          {shown ? (
            <Grades memory={memory} now={now} chosen={grade} onChoose={onGrade} />
          ) : (
            <>
              <p class="soft">Say it in your own words first.</p>
              <button type="button" class="button wide" onClick={onShow}>
                Show the answer
              </button>
            </>
          )}
        </div>
      </section>
      {card && <Card open={card} lesson={lesson} onClose={() => setCard(null)} />}
    </LessonHere.Provider>
  );
}

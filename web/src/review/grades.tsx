/** Four ways to say how well somebody knew it. Each one shows how high the sun will stand. */
import { capital } from '../lib/text';
import { choices, GRADES, type Grade, type Memory } from '../lib/memory';

const SUNS = {
  forgot: <path d="M27 46A11 11 0 0 0 49 46" class="grade-ring" />,
  hard: <path d="M27 42A11 11 0 0 1 49 42Z" class="nw-sun" />,
  good: <circle cx="38" cy="28" r="10.6" class="nw-sun" />,
  easy: <circle cx="38" cy="14" r="10.6" class="nw-sun" />,
};

export function Grades({ memory, now, chosen, onChoose }: { memory: Memory; now: number; chosen: Grade | null; onChoose(grade: Grade): void }) {
  const offers = choices(memory, now);
  return (
    <div class="grades">
      <p id="grades" class="soft">
        How well did you know it? It comes back in
      </p>
      <div role="group" aria-labelledby="grades">
        {GRADES.map((grade, n) => (
          <button key={grade} type="button" class="grade" aria-keyshortcuts={String(n + 1)} aria-pressed={chosen === grade} data-off={chosen !== null && chosen !== grade} onClick={() => onChoose(grade)}>
            <span class="grade-sky" aria-hidden="true">
              <svg viewBox="0 0 76 60">{SUNS[grade]}</svg>
            </span>
            <strong>{capital(grade)}</strong>
            <span class="soft">{offers[grade].days === 1 ? 'tomorrow' : offers[grade].say}</span>
            <kbd class="grade-key" aria-hidden="true">{n + 1}</kbd>
          </button>
        ))}
      </div>
    </div>
  );
}

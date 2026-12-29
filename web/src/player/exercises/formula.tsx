import { useRef } from 'preact/hooks';
import { names, parse } from '../../../../tools/runtime/expr.js';
import type { Formula } from '../../lib/content';
import { preview } from '../../lib/formula';
import { Icon } from '../../parts/icon';
import { isOver, type Props } from './common';

interface Key {
  /** What stands on the key, what it types and what a screen reader says. */
  face: string;
  types: string;
  said?: string;
}

const CALLS = ['sin', 'cos', 'tan', 'exp', 'ln', 'log10', 'log2', 'asin', 'acos', 'atan', 'sinh', 'cosh', 'tanh', 'abs', 'factorial'];
const DIGITS: Key[] = [...'1234567890'].map((digit) => ({ face: digit, types: digit }));
const SIGNS: Key[] = [
  { face: '+', types: '+', said: 'plus' },
  { face: '−', types: '-', said: 'minus' },
  { face: '×', types: '*', said: 'times' },
  { face: '/', types: '/', said: 'divided by' },
  { face: 'xⁿ', types: '^', said: 'to the power of' },
  { face: '(', types: '(', said: 'open bracket' },
  { face: ')', types: ')', said: 'close bracket' },
  { face: '√', types: 'sqrt(', said: 'square root' },
  { face: '.', types: '.', said: 'decimal point' },
];

/** The keys that this formula may need: its symbols, and the functions of the same family as the ones in the answers. */
function special(exercise: Formula): Key[] {
  const answers = [exercise.answer, ...(exercise.wrong ?? []).map((slip) => slip.answer)];
  const used = CALLS.filter((name) => answers.some((answer) => new RegExp(`\\b${name}\\(`).test(answer)));
  const families = [['sin', 'cos', 'tan'], ['exp', 'ln']].filter((family) => family.some((name) => used.includes(name))).flat();
  const constants = ['pi', 'e'].filter((name) => !(name in exercise.symbols) && answers.some((answer) => mentions(answer, name)));
  return [
    ...Object.keys(exercise.symbols).map((name) => ({ face: name, types: name, said: `${name}, ${exercise.symbols[name]!.means}` })),
    ...constants.map((name) => ({ face: name === 'pi' ? 'π' : name, types: name })),
    ...[...new Set([...families, ...used])].map((name) => ({ face: name, types: `${name}(` })),
  ];
}
function mentions(answer: string, name: string): boolean {
  try {
    return [...names(parse(answer))].includes(name) || new RegExp(`\\b${name}\\b`).test(answer);
  } catch {
    return false;
  }
}

export function FormulaParts({ exercise, now, put }: Props<Formula>) {
  const field = useRef<HTMLInputElement>(null);
  const text = now.draft as string;
  const symbols = Object.keys(exercise.symbols);
  const drawn = preview(text, symbols);

  const type = (words: string | null) => {
    const input = field.current!;
    let from = input.selectionStart ?? text.length;
    const to = input.selectionEnd ?? from;
    if (words === null && from === to) from -= /(?:[a-z][a-z0-9]+\(|.)$/i.exec(input.value.slice(0, from))?.[0].length ?? 0;
    input.setRangeText(words ?? '', from, to, 'end');
    put(input.value);
    input.focus();
  };
  const keys = (list: Key[], look: string) => (
    <div class={`keys ${look}`}>
      {list.map(({ face, types, said }) => (
        <button key={face} type="button" class="key" aria-label={said} onClick={() => type(types)}>
          {face}
        </button>
      ))}
      {look === 'signs' && (
        <button type="button" class="key" aria-label="Delete" onClick={() => type(null)}>
          <Icon name="delete-back" />
        </button>
      )}
    </div>
  );

  return (
    <div class="formula-parts">
      <ul class="symbols">
        {symbols.map((name) => (
          <li>
            <var>{name}</var> {exercise.symbols[name]!.means}
          </li>
        ))}
      </ul>
      <p class="paper" aria-hidden="true">
        {drawn ? <math dangerouslySetInnerHTML={{ __html: drawn }} /> : <span class="soft">…</span>}
      </p>
      <input
        ref={field}
        class="field wide"
        type="text"
        inputMode={typeof matchMedia !== 'undefined' && matchMedia('(pointer: coarse)').matches ? 'none' : 'text'}
        autocomplete="off"
        autocapitalize="off"
        autocorrect="off"
        spellcheck={false}
        enterkeyhint="done"
        placeholder="Type, or tap the keys"
        aria-label="Your formula"
        aria-describedby={now.note ? 'note' : undefined}
        aria-invalid={now.note !== null || now.result?.right === false}
        data-mark={now.result ? (now.result.right ? 'right' : 'wrong') : undefined}
        value={text}
        readOnly={isOver(now)}
        onInput={(event) => put(event.currentTarget.value)}
      />
      {!isOver(now) && (
        <>
          {keys(special(exercise), 'special')}
          {keys(DIGITS, 'digits')}
          {keys(SIGNS, 'signs')}
        </>
      )}
    </div>
  );
}

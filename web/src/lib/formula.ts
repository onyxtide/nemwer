/** Formulas as people type them, and as they look on paper. The shared parser in tools/runtime reads the tidy form. */
import { names, parse } from '../../../tools/runtime/expr.js';

type Tree = [string, ...unknown[]];

const FUNCTIONS = ['sqrt', 'cbrt', 'exp', 'ln', 'log10', 'log2', 'asin', 'acos', 'atan', 'sinh', 'cosh', 'tanh', 'sin', 'cos', 'tan', 'abs', 'floor', 'ceil', 'round', 'factorial', 'choose', 'min', 'max'];
const GREEK: Record<string, string> = {
  alpha: 'α', beta: 'β', gamma: 'γ', delta: 'δ', epsilon: 'ε', zeta: 'ζ', eta: 'η', theta: 'θ', kappa: 'κ', lambda: 'λ', mu: 'μ', nu: 'ν', xi: 'ξ',
  pi: 'π', rho: 'ρ', sigma: 'σ', tau: 'τ', phi: 'φ', chi: 'χ', psi: 'ψ', omega: 'ω', Gamma: 'Γ', Delta: 'Δ', Theta: 'Θ', Lambda: 'Λ', Sigma: 'Σ', Phi: 'Φ', Psi: 'Ψ', Omega: 'Ω',
};
const LETTERS = Object.fromEntries(Object.entries(GREEK).map(([name, sign]) => [sign, name]));
const RAISED: Record<string, string> = { '⁰': '0', '¹': '1', '²': '2', '³': '3', '⁴': '4', '⁵': '5', '⁶': '6', '⁷': '7', '⁸': '8', '⁹': '9', '⁻': '-' };

type Token = { kind: 'number' | 'name' | 'call' | 'open' | 'close' | 'sign' | 'other'; text: string };

/** Cuts a run of letters into names that mean something here, such as xy into x and y. */
function cut(word: string, symbols: string[]): Token[] | null {
  const known: [string, Token['kind']][] = [...symbols.map((name): [string, 'name'] => [name, 'name']), ...FUNCTIONS.map((name): [string, 'call'] => [name, 'call']), ['log', 'call'], ['pi', 'name'], ['e', 'name']];
  known.sort((a, b) => b[0].length - a[0].length);
  const find = (rest: string, exact: boolean): Token[] | null => {
    if (!rest) return [];
    const digits = /^\d+/.exec(rest);
    if (digits && rest !== word) {
      const after = find(rest.slice(digits[0].length), exact);
      if (after) return [{ kind: 'number', text: digits[0] }, ...after];
    }
    for (const [name, kind] of known) {
      const start = rest.slice(0, name.length);
      if (start !== name && (exact || start.toLowerCase() !== name.toLowerCase())) continue;
      const after = find(rest.slice(name.length), exact);
      if (after) return [{ kind, text: name === 'log' ? 'log10' : name }, ...after];
    }
    return null;
  };
  return find(word, true) ?? find(word, false);
}

function tokens(text: string, symbols: string[]): Token[] {
  const words = text
    .replace(/[−–]/g, '-')
    .replace(/[×·∙⋅]/g, '*')
    .replace(/[÷∶]/g, '/')
    .replace(/[⁰¹²³⁴⁵⁶⁷⁸⁹⁻]+/g, (run) => `^(${[...run].map((sign) => RAISED[sign]).join('')})`)
    .replace(/√/g, ' sqrt ')
    .replace(/∛/g, ' cbrt ')
    .replace(/[α-ωΑ-Ω]/g, (letter) => ` ${LETTERS[letter] ?? letter} `);
  const found: Token[] = [];
  const pattern = /\s*(?:((?:\d+\.?\d*|\.\d+)(?:[eE][-+]?\d+)?)|([A-Za-z][A-Za-z0-9_]*)|(\()|(\))|([-+*/^,<>=!|])|(\S))/y;
  for (let match = pattern.exec(words); match; match = pattern.exec(words)) {
    const [, number, name, open, close, sign, other] = match;
    if (number) found.push({ kind: 'number', text: number });
    else if (name) found.push(...(cut(name, symbols) ?? [{ kind: 'name' as const, text: name }]));
    else if (open) found.push({ kind: 'open', text: '(' });
    else if (close) found.push({ kind: 'close', text: ')' });
    else if (sign) found.push({ kind: 'sign', text: sign });
    else found.push({ kind: 'other', text: other! });
  }
  return found;
}

/** Puts in the signs and brackets that people leave out: 2x sin x becomes 2*x*sin(x). */
export function tidy(text: string, symbols: string[]): string {
  let list = tokens(text, symbols);

  // |x| is the size of x: the first bar opens and the next one closes
  let bars = 0;
  list = list.flatMap((token): Token[] => {
    if (token.text !== '|') return [token];
    return bars++ % 2 === 0 ? [{ kind: 'call', text: 'abs' }, { kind: 'open', text: '(' }] : [{ kind: 'close', text: ')' }];
  });

  const matching = (from: number) => {
    let depth = 0;
    for (let n = from; n < list.length; n++) {
      if (list[n]!.kind === 'open') depth++;
      if (list[n]!.kind === 'close' && --depth === 0) return n;
    }
    return list.length - 1;
  };
  /** One factor with its power, as text, and where the next one starts. */
  const factor = (at: number): [string, number] => {
    const token = list[at]!;
    let made: string;
    let next: number;
    if (token.kind === 'open') {
      const end = matching(at);
      const closed = list[end]?.kind === 'close';
      made = `(${write(at + 1, closed ? end : list.length)}${closed ? ')' : ''}`;
      next = closed ? end + 1 : list.length;
    } else if (token.kind === 'call') {
      let power = '';
      next = at + 1;
      if (list[next]?.text === '^') [power, next] = raised(next); // sin^2(x)
      if (list[next]?.kind === 'open') {
        const [inside, after] = factor(next);
        const [body, rest] = splitPower(inside);
        made = token.text + body;
        power += rest;
        next = after;
      } else if (next < list.length && list[next]!.kind !== 'close' && list[next]!.kind !== 'sign') {
        // sin 2x means sin(2x), up to the next sign or function
        const parts: string[] = [];
        while (next < list.length && ['number', 'name', 'open'].includes(list[next]!.kind)) {
          const [part, after] = factor(next);
          parts.push(part);
          next = after;
        }
        made = `${token.text}(${parts.join('*')})`;
      } else made = token.text;
      if (power) made = `(${made})${power}`;
      return [made, next];
    } else {
      made = token.text;
      next = at + 1;
    }
    if (list[next]?.text === '!') {
      made = `factorial${made.startsWith('(') ? made : `(${made})`}`;
      next++;
    }
    if (list[next]?.text === '^') {
      const [power, after] = raised(next);
      made += power;
      next = after;
    }
    return [made, next];
  };
  /** A bracket and the power behind it, apart. */
  const splitPower = (text: string): [string, string] => {
    let depth = 0;
    for (let n = 0; n < text.length; n++) {
      if (text[n] === '(') depth++;
      if (text[n] === ')' && --depth === 0) return [text.slice(0, n + 1), text.slice(n + 1)];
    }
    return [text, ''];
  };
  const raised = (at: number): [string, number] => {
    let next = at + 1;
    let made = '^';
    while (list[next]?.text === '-' || list[next]?.text === '+') made += list[next++]!.text;
    if (next >= list.length || list[next]!.kind === 'close' || list[next]!.kind === 'sign') return [made, next];
    const [body, after] = factor(next);
    return [made + body, after];
  };
  const write = (from: number, to: number): string => {
    let made = '';
    let joined = false; // whether the last piece was a factor
    for (let at = from; at < to; ) {
      const token = list[at]!;
      if (token.kind === 'sign' || token.kind === 'close' || token.kind === 'other') {
        made += token.text;
        joined = token.kind === 'close';
        at++;
        continue;
      }
      const [part, next] = factor(at);
      made += (joined ? '*' : '') + part;
      joined = true;
      at = next;
    }
    return made;
  };
  return write(0, list.length);
}

const PLACE = 'MISSING';
const sign = (text: string) => `<mo>${text}</mo>`;
const escape = (text: string) => text.replace(/[&<>"]/g, (letter) => `&#${letter.charCodeAt(0)};`);

const letter = (name: string) => `<mi>${escape(GREEK[name] ?? name)}</mi>`;
function word(name: string): string {
  if (name === PLACE) return '<mi>□</mi>';
  const parts = /^([A-Za-z]+?)_?(\d+)$/.exec(name) ?? /^([A-Za-z]+)_([A-Za-z0-9]+)$/.exec(name);
  if (!parts) return letter(name);
  return `<msub>${letter(parts[1]!)}${/^\d+$/.test(parts[2]!) ? `<mn>${parts[2]}</mn>` : letter(parts[2]!)}</msub>`;
}

const HEIGHT: Record<string, number> = { '+': 1, '-': 1, minus: 1, '*': 2, '/': 4, '^': 3, number: 4, name: 4, call: 4 };
const heightOf = (tree: Tree) => HEIGHT[tree[0]] ?? 0;

function draw(tree: Tree): string {
  const [kind, ...parts] = tree;
  const [left, right] = parts as Tree[];
  const inside = (part: Tree, least: number) => (heightOf(part) < least ? `<mrow>${sign('(')}${draw(part)}${sign(')')}</mrow>` : draw(part));
  switch (kind) {
    case 'number':
      return `<mn>${parts[0]}</mn>`;
    case 'name':
      return word(parts[0] as string);
    case 'minus':
      return `<mrow>${sign('−')}${inside(left!, 2)}</mrow>`;
    case '+':
      return `<mrow>${draw(left!)}${sign('+')}${right![0] === 'minus' ? inside(right!, 2) : draw(right!)}</mrow>`;
    case '-':
      return `<mrow>${draw(left!)}${sign('−')}${inside(right!, 2)}</mrow>`;
    case '*': {
      const first = (part: Tree): Tree => (part[0] === '*' || part[0] === '^' ? first(part[1] as Tree) : part);
      const joined = first(right!)[0] === 'number' ? '×' : '\u2062';
      return `<mrow>${inside(left!, 2)}${sign(joined)}${inside(right!, 2)}</mrow>`;
    }
    case '/':
      return `<mfrac>${row(left!)}${row(right!)}</mfrac>`;
    case '^': {
      const base = left![0] === '/' || (left![0] === 'call' && left![1] !== 'abs') ? `<mrow>${sign('(')}${draw(left!)}${sign(')')}</mrow>` : inside(left!, 4);
      return `<msup>${base}${row(right!)}</msup>`;
    }
    case 'call': {
      const [name, ...values] = parts as [string, ...Tree[]];
      const value = values[0]!;
      if (name === 'sqrt') return `<msqrt>${draw(value)}</msqrt>`;
      if (name === 'cbrt') return `<mroot>${row(value)}<mn>3</mn></mroot>`;
      if (name === 'abs') return `<mrow>${sign('|')}${draw(value)}${sign('|')}</mrow>`;
      if (name === 'floor') return `<mrow>${sign('⌊')}${draw(value)}${sign('⌋')}</mrow>`;
      if (name === 'ceil') return `<mrow>${sign('⌈')}${draw(value)}${sign('⌉')}</mrow>`;
      if (name === 'factorial') return `<mrow>${inside(value, 4)}${sign('!')}</mrow>`;
      if (name === 'choose') return `<mrow>${sign('(')}<mfrac linethickness="0">${row(value)}${row(values[1]!)}</mfrac>${sign(')')}</mrow>`;
      const log = /^log(\d+)$/.exec(name);
      const shown = log ? `<msub><mi>log</mi><mn>${log[1]}</mn></msub>` : `<mi>${escape(name)}</mi>`;
      return `<mrow>${shown}${sign('\u2061')}${sign('(')}${values.map(draw).join(sign(','))}${sign(')')}</mrow>`;
    }
    default: // comparisons
      return `<mrow>${draw(left!)}${sign(escape(kind))}${draw(right!)}</mrow>`;
  }
}
/** Children of a fraction or a power count as one, so more than one element needs a row around it. */
const row = (tree: Tree) => draw(tree);

export const mathml = (tree: Tree): string => `<math>${draw(tree)}</math>`;

/** What somebody has typed so far, with a small box where something is still missing. */
export function preview(text: string, symbols: string[]): string | null {
  if (!text.trim()) return null;
  const start = tidy(text, symbols);
  const open = ')'.repeat(Math.max(0, (start.match(/\(/g) ?? []).length - (start.match(/\)/g) ?? []).length));
  for (const tail of [open, PLACE + open, `(${PLACE})${open}`]) {
    try {
      const tree = parse(start + tail) as Tree;
      if ([...names(tree)].some((name) => name !== PLACE && name.includes(PLACE))) continue;
      const drawn = draw(tree);
      return drawn.startsWith('<mrow>') ? drawn.slice(6, -7) : drawn;
    } catch {
      // the next tail may fit
    }
  }
  return null;
}

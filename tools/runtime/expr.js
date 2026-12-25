// The small formula language that lessons, the app and the checks share.
// tools/nemwer/expr.py does the same, and tools/tests/vectors/expressions.json holds the examples that both
// must agree on. Nothing is ever run as code: a formula is read into a tree and worked out piece by piece.

const MAX_LENGTH = 2000;
const MAX_DEPTH = 60;
const CLOSE = 1e-9;
const REST = 1e-14; // of the larger part: what rounding can leave behind when two parts cancel

export const CONSTANTS = { pi: Math.PI, e: Math.E };

/** The formula can't be read, or uses a name that nobody defined. */
export class ExpressionError extends Error {}

class NoValue extends Error {}

function whole(value) {
  if (value < 0 || value !== Math.trunc(value) || value > 170) throw new NoValue();
  return value;
}

function factorial(n) {
  let product = 1;
  for (let i = 2; i <= whole(n); i++) product *= i;
  return product;
}

function choose(n, k) {
  whole(n);
  whole(k);
  if (k > n) return 0;
  let result = 1;
  for (let i = 1; i <= Math.min(k, n - k); i++) result = Math.round((result * (n - i + 1)) / i);
  return result;
}

/** sin(pi) is 0, and not 1.2e-16, because pi has only 16 digits here. */
const exact = (turn) => (angle) => {
  const value = turn(angle);
  return Math.abs(value) <= REST * Math.abs(angle) ? 0 : value;
};

// name: [function, fewest arguments, most arguments]
const FUNCTIONS = {
  sqrt: [Math.sqrt, 1, 1],
  cbrt: [Math.cbrt, 1, 1],
  exp: [Math.exp, 1, 1],
  ln: [Math.log, 1, 1],
  log10: [Math.log10, 1, 1],
  log2: [Math.log2, 1, 1],
  sin: [exact(Math.sin), 1, 1],
  cos: [exact(Math.cos), 1, 1],
  tan: [exact(Math.tan), 1, 1],
  asin: [Math.asin, 1, 1],
  acos: [Math.acos, 1, 1],
  atan: [Math.atan, 1, 1],
  sinh: [Math.sinh, 1, 1],
  cosh: [Math.cosh, 1, 1],
  tanh: [Math.tanh, 1, 1],
  abs: [Math.abs, 1, 1],
  floor: [Math.floor, 1, 1],
  ceil: [Math.ceil, 1, 1],
  round: [(x) => Math.floor(x + 0.5), 1, 1],
  factorial: [factorial, 1, 1],
  choose: [choose, 2, 2],
  min: [Math.min, 2, 20],
  max: [Math.max, 2, 20],
};
const COMPARISONS = ["==", "!=", "<=", ">=", "<", ">"];

const TOKEN = /\s*(?:((?:\d+\.?\d*|\.\d+)(?:[eE][-+]?\d+)?)(?![\d.])|([A-Za-z][A-Za-z0-9_]*)|(==|!=|<=|>=|[-+*/^(),<>]))/y;

function read(source) {
  if (source.length > MAX_LENGTH) throw new ExpressionError("The formula is too long.");
  const text = source.trimEnd();
  const tokens = [];
  TOKEN.lastIndex = 0;
  while (TOKEN.lastIndex < text.length) {
    const start = TOKEN.lastIndex;
    const match = TOKEN.exec(text);
    if (!match) throw new ExpressionError(`“${text.slice(start).trim().slice(0, 12)}” can't be read in a formula.`);
    tokens.push(match[1] !== undefined ? ["number", match[1]] : match[2] !== undefined ? ["name", match[2]] : ["sign", match[3]]);
  }
  return tokens;
}

/** A formula becomes nested lists, such as ["+", ["number", 1], ["name", "x"]]. */
export function parse(source) {
  const tokens = read(String(source));
  let at = 0;
  let depth = 0;

  const peek = () => tokens[at] ?? ["end", ""];
  const isSign = (sign) => peek()[0] === "sign" && peek()[1] === sign;
  const deeper = (work) => {
    if (++depth > MAX_DEPTH) throw new ExpressionError("The formula is nested too deeply.");
    const tree = work();
    depth--;
    return tree;
  };
  const take = (sign) => {
    if (sign !== undefined && !isSign(sign)) throw new ExpressionError(`Expected “${sign}” but found “${peek()[1]}”.`);
    return tokens[at++] ?? ["end", ""];
  };

  const sum = () =>
    deeper(() => {
      let tree = product();
      while (isSign("+") || isSign("-")) tree = [take()[1], tree, product()];
      return tree;
    });

  const product = () => {
    let tree = signed();
    for (;;) {
      if (isSign("*") || isSign("/")) tree = [take()[1], tree, signed()];
      else if (tokens[at - 1]?.[0] === "number" && (peek()[0] === "name" || isSign("("))) tree = ["*", tree, power()];
      else return tree;
    }
  };

  const signed = () => {
    if (isSign("-")) {
      take();
      return deeper(() => ["minus", signed()]);
    }
    if (isSign("+")) {
      take();
      return signed();
    }
    return power();
  };

  const power = () => {
    const base = atom();
    if (!isSign("^")) return base;
    take();
    return deeper(() => ["^", base, signed()]);
  };

  const atom = () => {
    const [kind, value] = take();
    if (kind === "number") return ["number", Number(value)];
    if (kind === "name") {
      if (isSign("(") || Object.hasOwn(FUNCTIONS, value)) return call(value);
      if (value === "i") throw new ExpressionError("“i” is kept for complex numbers. Use another name.");
      return ["name", value];
    }
    if (kind === "sign" && value === "(") {
      const tree = sum();
      take(")");
      return tree;
    }
    throw new ExpressionError(value ? `“${value}” doesn't fit here.` : "The formula stops too early.");
  };

  const call = (name) => {
    if (!Object.hasOwn(FUNCTIONS, name)) throw new ExpressionError(`“${name}” is not a function that formulas know.`);
    const [, fewest, most] = FUNCTIONS[name];
    take("(");
    const items = [sum()];
    while (isSign(",")) {
      take();
      items.push(sum());
    }
    take(")");
    if (items.length < fewest || items.length > most) throw new ExpressionError(`${name}() takes another number of values.`);
    return ["call", name, ...items];
  };

  if (!tokens.length) throw new ExpressionError("The formula is empty.");
  let tree = sum();
  if (peek()[0] === "sign" && COMPARISONS.includes(peek()[1])) {
    tree = [take()[1], tree, sum()];
  }
  if (peek()[0] !== "end") throw new ExpressionError(`“${peek()[1]}” doesn't fit here.`);
  return tree;
}

/** The variables in a formula, without constants and functions. */
export function names(tree) {
  if (tree[0] === "name") return new Set(Object.hasOwn(CONSTANTS, tree[1]) ? [] : [tree[1]]);
  const found = new Set();
  for (const part of tree.slice(1)) if (Array.isArray(part)) for (const name of names(part)) found.add(name);
  return found;
}

/** The value of a formula, or null where it has none (such as 1/0) or gets too large. */
export function evaluate(tree, where = {}) {
  try {
    return work(tree, where);
  } catch (error) {
    if (error instanceof NoValue) return null;
    throw error;
  }
}

function finite(value) {
  if (!Number.isFinite(value)) throw new NoValue();
  return value;
}

function work(tree, where) {
  const kind = tree[0];
  if (kind === "number") return finite(tree[1]);
  if (kind === "name") {
    const name = tree[1];
    if (Object.hasOwn(where, name)) {
      if (where[name] === null) throw new NoValue();
      return Number(where[name]);
    }
    if (Object.hasOwn(CONSTANTS, name)) return CONSTANTS[name];
    throw new ExpressionError(`“${name}” is not defined here.`);
  }
  if (kind === "minus") return -work(tree[1], where);
  if (kind === "call") return finite(FUNCTIONS[tree[1]][0](...tree.slice(2).map((part) => work(part, where))));
  const left = work(tree[1], where);
  const right = work(tree[2], where);
  if (kind === "+" || kind === "-") {
    const value = finite(kind === "+" ? left + right : left - right);
    return Math.abs(value) <= REST * Math.max(Math.abs(left), Math.abs(right)) ? 0 : value;
  }
  if (kind === "*") return finite(left * right);
  if (kind === "/") return finite(left / right);
  if (kind === "^") return finite(left ** right);
  const equal = close(left, right);
  if (kind === "==") return equal;
  if (kind === "!=") return !equal;
  if (kind === "<") return left < right && !equal;
  if (kind === ">") return left > right && !equal;
  if (kind === "<=") return left < right || equal;
  return left > right || equal;
}

/** Equal up to rounding. Only the ratio counts, so 1e-31 and 2e-31 are different. */
export function close(a, b, relative = CLOSE, absolute = 1e-300) {
  return a === b || Math.abs(a - b) <= Math.max(relative * Math.max(Math.abs(a), Math.abs(b)), absolute);
}

/** Places to compare two formulas. They are the same on every device. */
function sample(symbols, count = 24) {
  let state = 20261222;
  const dice = () => {
    state = (Math.imul(state, 1664525) + 1013904223) >>> 0;
    return state / 2 ** 32;
  };
  return Array.from({ length: count }, () =>
    Object.fromEntries(Object.keys(symbols).sort().map((name) => [name, symbols[name][0] + (symbols[name][1] - symbols[name][0]) * dice()])),
  );
}

/** Whether two formulas have the same value wherever either of them has one. `symbols` gives a range for each name. */
export function same(a, b, symbols) {
  const pairs = [];
  for (const spot of sample(symbols)) {
    const left = evaluate(a, spot);
    const right = evaluate(b, spot);
    if (left === null && right === null) continue;
    if (left === null || right === null) return false;
    pairs.push([left, right]);
  }
  if (!pairs.length) throw new ExpressionError("The formulas have no value to compare.");
  // terms that cancel leave rounding noise, so differences are measured against the largest value
  const scale = Math.max(...pairs.flat().map(Math.abs));
  return pairs.every(([left, right]) => close(left, right, 1e-9, scale * 1e-12));
}

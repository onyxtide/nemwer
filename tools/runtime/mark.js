// Decides whether an answer is right and what the learner reads next.
// tools/nemwer/marking.py makes the same decision for the checks and shows what an answer looks like for each
// type. tools/tests/vectors/marking.json holds the examples that both must agree on.
//
// `mark` returns:
//   right    whether the whole answer is right
//   say      the texts to show, as blocks
//   at       for answers with several parts, what each text is about: the option, gap, item or place, counted from 0
//   parts    for answers with several parts, which of them are right
//   test     for a wrong formula, a place to try it: what it gives there, and what it should give
//   missing  for “pick many”: nothing is wrong yet, but something is missing
//   mixes_up the other concepts that this answer really belongs to

import { close, evaluate, names, parse, same } from "./expr.js";

export function mark(exercise, answer) {
  try {
    return { mixes_up: [], ...MARK[exercise.type](exercise, answer) };
  } catch (error) {
    if (error instanceof RangeError) throw error;
    return { right: false, say: exercise.otherwise ? [exercise.otherwise] : [], mixes_up: [] };
  }
}

/** The controls of an explore exercise together with everything that is worked out from them. */
export function exploreValues(exercise, controls) {
  const known = { ...controls };
  for (const { name, formula } of exercise.values ?? []) known[name] = evaluate(parse(formula), known);
  return known;
}

const all = (parts) => parts.length > 0 && parts.every(Boolean);
/** Two replies are enough to read. The next try brings the others. */
const first = (replies) => ({ say: replies.slice(0, 2).map(({ say }) => say), at: replies.slice(0, 2).map(({ at }) => at) });
const mixed = (slips) => [...new Set(slips.flatMap((slip) => slip?.mixes_up ?? []))];

const MARK = {
  choice(exercise, answer) {
    const picked = [...new Set(answer)].filter((n) => exercise.options[n]).sort((a, b) => a - b);
    const wanted = exercise.options.flatMap((option, n) => (option.correct ? [n] : []));
    const right = picked.length === wanted.length && picked.length === new Set(answer).size && picked.every((n, i) => n === wanted[i]);
    const missing = !right && picked.length > 0 && picked.every((n) => exercise.options[n].correct);
    const options = picked.map((n) => exercise.options[n]);
    return { right, missing, say: options.map((option) => option.say), at: picked, mixes_up: mixed(options) };
  },

  predict(exercise, answer) {
    const parts = exercise.items.map((item, n) => item.goes === answer[n]);
    return { right: all(parts), parts, say: exercise.items.map((item) => item.say), mixes_up: mixed(exercise.items.filter((_, n) => !parts[n])) };
  },

  number(exercise, answer) {
    if (typeof answer !== "number" || !Number.isFinite(answer)) return { right: false, say: [exercise.otherwise] };
    const far = (value) => Math.abs(answer - value);
    // the room around a slip grows and shrinks with its size, so that 0.6 is not taken for 0.36 when 36 has a tolerance of 0.5
    const room = (value) => exercise.tolerance * (exercise.answer ? Math.abs(value / exercise.answer) : 1);
    const near = (value) => far(value) <= room(value) * (1 + 1e-9) || close(answer, value);
    if (near(exercise.answer)) return { right: true, say: [exercise.right] };
    const slips = exercise.wrong ?? [];
    const [exact] = slips.filter((wrong) => wrong.answer !== undefined && near(wrong.answer)).sort((a, b) => far(a.answer) - far(b.answer));
    const slip = exact ?? slips.find((wrong) => answer > wrong.above || answer < wrong.below);
    return { right: false, say: [slip ? slip.say : exercise.otherwise], mixes_up: mixed([slip]) };
  },

  formula(exercise, answer) {
    const tree = parse(answer);
    const ranges = Object.fromEntries(Object.entries(exercise.symbols).map(([name, symbol]) => [name, [symbol.from, symbol.to]]));
    if ([...names(tree)].some((name) => !Object.hasOwn(ranges, name))) return { right: false, say: [exercise.otherwise] };
    if (same(parse(exercise.answer), tree, ranges)) return { right: true, say: [exercise.right] };
    const slip = (exercise.wrong ?? []).find((wrong) => same(parse(wrong.answer), tree, ranges));
    return { right: false, say: [slip ? slip.say : exercise.otherwise], mixes_up: mixed([slip]), test: tried(exercise, tree) };
  },

  fill(exercise, answer) {
    const parts = exercise.gaps.map((gap, n) => gap === answer[n]);
    if (all(parts)) return { right: true, parts, say: [exercise.right] };
    const wrong = exercise.wrong ?? [];
    const slips = exercise.gaps.flatMap((gap, at) => {
      if (parts[at]) return [];
      const own = wrong.filter((slip) => slip.tile === answer[at]);
      const slip = own.find((one) => one.gap === gap) ?? own.find((one) => !one.gap) ?? wrong.find((one) => !one.tile && one.gap === gap);
      return slip ? [{ ...slip, at }] : [];
    });
    return { right: false, parts, ...first(slips), mixes_up: mixed(slips) };
  },

  order(exercise, answer) {
    const parts = exercise.items.map((_, n) => answer[n] === n);
    if (all(parts)) return { right: true, parts, say: [exercise.right] };
    // each item says why it comes after the one before it, and in a wrong order at least one of them doesn't
    const slips = exercise.items.flatMap((item, at) => (at > 0 && item.say && answer.indexOf(at) < answer.indexOf(at - 1) ? [{ ...item, at }] : []));
    return { right: false, parts, ...first(slips) };
  },

  sort(exercise, answer) {
    // parts and texts follow the items in the order of the lesson, group by group
    const items = exercise.groups.flatMap((group, n) => group.items.map((item) => ({ ...item, group: n })));
    const parts = items.map((item) => answer[item.group].includes(item.key) && !answer.some((group, n) => n !== item.group && group.includes(item.key)));
    return { right: all(parts), parts, say: items.map((item) => item.say), mixes_up: mixed(items.filter((_, n) => !parts[n])) };
  },

  label(exercise, answer) {
    const parts = exercise.places.map((place, n) => place.name === answer[n]);
    if (all(parts)) return { right: true, parts, say: [exercise.right] };
    return { right: false, parts, ...first(exercise.places.flatMap((place, at) => (parts[at] ? [] : [{ ...place, at }]))) };
  },

  spot(exercise, answer) {
    const picked = (exercise.lines ?? exercise.places)[answer];
    return { right: Boolean(picked?.correct), say: picked ? [picked.say] : [], mixes_up: mixed([picked]) };
  },

  explore(exercise, answer) {
    const known = exploreValues(exercise, answer);
    const right = exercise.controls.every((control) => Object.hasOwn(answer, control.id)) && exercise.goal.every((goal) => evaluate(parse(goal), known) === true);
    if (right) return { right, say: [exercise.right] };
    const slip = (exercise.wrong ?? []).find((wrong) => evaluate(parse(wrong.when), known) === true);
    return { right, say: slip ? [slip.say] : [], mixes_up: mixed([slip]) };
  },
};

/** A place with small whole numbers where a wrong formula gives something else than the right one. */
function tried(exercise, tree) {
  const right = parse(exercise.answer);
  const symbols = Object.entries(exercise.symbols);
  const places = symbols.map(([, { from, to }]) => {
    const whole = [1, 2, 3, 4, 5, 6, 0, -1, -2].filter((n) => n >= from && n <= to);
    return whole.length ? whole : [(from + to) / 2];
  });
  for (let n = 0; n < 9; n++) {
    const at = Object.fromEntries(symbols.map(([name], i) => [name, places[i][(n + i) % places[i].length]]));
    const [yours, wanted] = [evaluate(tree, at), evaluate(right, at)];
    if (![yours, wanted].every(Number.isFinite)) continue;
    if (Math.abs(yours - wanted) > 0.02 * Math.max(Math.abs(yours), Math.abs(wanted))) return { at, yours, right: wanted };
  }
  return undefined;
}

/**
 * What somebody can still read after the right answer: why the others are wrong. Each has `what`, which is a text
 * as blocks, a number or a formula, and `say`.
 */
export function others(exercise, answer) {
  const left = (list) => list.flatMap((one, n) => (one.correct || one.picture || [answer].flat().includes(n) ? [] : [{ what: one.text ?? one.find, say: one.say }]));
  switch (exercise.type) {
    case "choice":
      return left(exercise.options);
    case "spot":
      return left(exercise.lines ?? exercise.places);
    case "number":
    case "formula":
      return (exercise.wrong ?? []).flatMap((slip) => (slip.answer === undefined ? [] : [{ what: slip.answer, say: slip.say }]));
    default:
      return [];
  }
}

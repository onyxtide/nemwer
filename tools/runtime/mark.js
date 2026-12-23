// Decides whether an answer is right and what the learner reads next.
// tools/nemwer/marking.py makes the same decision for the checks and shows what an answer looks like for each
// type. tools/tests/vectors/marking.json holds the examples that both must agree on.
//
// `mark` returns:
//   right    whether the whole answer is right
//   say      the texts to show, as blocks
//   parts    for answers with several parts, which of them are right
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
const feedback = (exercise, right) => [right ? exercise.right : exercise.otherwise];
const mixed = (slips) => [...new Set(slips.flatMap((slip) => slip?.mixes_up ?? []))];

const MARK = {
  choice(exercise, answer) {
    const picked = [...new Set(answer)].filter((n) => exercise.options[n]).sort((a, b) => a - b);
    const wanted = exercise.options.flatMap((option, n) => (option.correct ? [n] : []));
    const right = picked.length === wanted.length && picked.length === new Set(answer).size && picked.every((n, i) => n === wanted[i]);
    const missing = !right && picked.length > 0 && picked.every((n) => exercise.options[n].correct);
    const options = picked.map((n) => exercise.options[n]);
    return { right, missing, say: options.map((option) => option.say), mixes_up: mixed(options) };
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
    const [slip] = (exercise.wrong ?? []).filter((wrong) => near(wrong.answer)).sort((a, b) => far(a.answer) - far(b.answer));
    return { right: false, say: [slip ? slip.say : exercise.otherwise], mixes_up: mixed([slip]) };
  },

  formula(exercise, answer) {
    const tree = parse(answer);
    const ranges = Object.fromEntries(Object.entries(exercise.symbols).map(([name, symbol]) => [name, [symbol.from, symbol.to]]));
    if ([...names(tree)].some((name) => !Object.hasOwn(ranges, name))) return { right: false, say: [exercise.otherwise] };
    if (same(parse(exercise.answer), tree, ranges)) return { right: true, say: [exercise.right] };
    const slip = (exercise.wrong ?? []).find((wrong) => same(parse(wrong.answer), tree, ranges));
    return { right: false, say: [slip ? slip.say : exercise.otherwise], mixes_up: mixed([slip]) };
  },

  fill(exercise, answer) {
    const parts = exercise.gaps.map((gap, n) => gap === answer[n]);
    if (all(parts)) return { right: true, parts, say: [exercise.right] };
    const slips = (exercise.wrong ?? []).filter((wrong) => answer.some((tile, n) => !parts[n] && tile === wrong.tile));
    return { right: false, parts, say: slips.length ? slips.map((slip) => slip.say) : [exercise.otherwise], mixes_up: mixed(slips) };
  },

  order(exercise, answer) {
    const parts = exercise.items.map((_, n) => answer[n] === n);
    return { right: all(parts), parts, say: feedback(exercise, all(parts)) };
  },

  sort(exercise, answer) {
    // parts and texts follow the items in the order of the lesson, group by group
    const items = exercise.groups.flatMap((group, n) => group.items.map((item) => ({ ...item, group: n })));
    const parts = items.map((item) => answer[item.group].includes(item.key) && !answer.some((group, n) => n !== item.group && group.includes(item.key)));
    return { right: all(parts), parts, say: items.map((item) => item.say), mixes_up: mixed(items.filter((_, n) => !parts[n])) };
  },

  label(exercise, answer) {
    const parts = exercise.places.map((place, n) => place.name === answer[n]);
    return { right: all(parts), parts, say: feedback(exercise, all(parts)) };
  },

  spot(exercise, answer) {
    const picked = (exercise.lines ?? exercise.places)[answer];
    return { right: Boolean(picked?.correct), say: picked ? [picked.say] : [], mixes_up: mixed([picked]) };
  },

  explore(exercise, answer) {
    const known = exploreValues(exercise, answer);
    const right = exercise.controls.every((control) => Object.hasOwn(answer, control.id)) && exercise.goal.every((goal) => evaluate(parse(goal), known) === true);
    return { right, say: feedback(exercise, right) };
  },
};

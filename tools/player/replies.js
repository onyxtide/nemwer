// What to read about an answer, as blocks. The website, the app and the test page all use it.
//
// An answer with several parts gets a reply to each part that went wrong. Then somebody has to see at once which part
// is meant, so its name comes first, in bold.

import { others } from "../runtime/mark.js";
import { show } from "./graph.js";

const words = (text) => ({ type: "text", text });
const line = (...content) => ({ type: "paragraph", content });
const measure = (value, unit) => (unit ? `${value}${/^[%°]/.test(unit) ? "" : "\u00a0"}${unit}` : value);

/** The pieces of a short text. */
const piecesOf = (blocks) => blocks.flatMap((block) => (block.type === "paragraph" ? block.content : block.type === "list" ? block.items.flat() : [{ ...block, type: "maths" }]));

function withName(name, blocks) {
  const last = name.at(-1);
  const end = last.type === "text" && /[.!?]$/.test(last.text) ? " " : ": ";
  const [first, ...rest] = blocks;
  const bold = { type: "strong", content: [...name, words(end)] };
  return first?.type === "paragraph" ? [{ ...first, content: [bold, ...first.content] }, ...rest] : [line(bold), ...blocks];
}

/** What the reply number `n` of an order, a fill and so on is about. */
function nameOf(exercise, answer, n) {
  switch (exercise.type) {
    case "choice": {
      const option = exercise.options[n];
      return option.text ? piecesOf(option.text) : [words(option.picture.alt)];
    }
    case "fill":
      return [words(answer[n])];
    case "order":
      return [words("“"), ...piecesOf(exercise.items[n].text), words("” before “"), ...piecesOf(exercise.items[n - 1].text), words("”")];
    case "label":
      return [words(`Point ${n + 1}`)];
    default:
      return null;
  }
}

/** The texts to show for an answer, once `mark` has found out whether it is right. */
export function replies(exercise, answer, { say, at, test }) {
  const texts = say.filter(Boolean).map((blocks, n) => {
    // with one option, everybody knows what is meant
    const name = at && !(exercise.type === "choice" && at.length < 2) ? nameOf(exercise, answer, at[n]) : null;
    return name ? withName(name, blocks) : blocks;
  });
  if (test) {
    const place = Object.entries(test.at).map(([name, value]) => `${name} = ${show(value)}`);
    texts.push([line(words(`Try it with ${place.join(" and ")}. Your formula gives ${show(test.yours)}, and it should be ${show(test.right)}.`))]);
  }
  return texts;
}

/** The replies to the other wrong answers, for "Why not the others?" after the right one. */
export const otherReplies = (exercise, answer) =>
  others(exercise, answer).map(({ what, say }) => {
    const name = typeof what === "number" ? [words(measure(show(what), exercise.unit))] : typeof what === "string" ? [words(what)] : piecesOf(what);
    return withName(name, say);
  });

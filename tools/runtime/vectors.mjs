// Runs the examples that the Python tests send, so that both sides can be compared.

import { ExpressionError, evaluate, parse, same } from "./expr.js";
import { mark } from "./mark.js";

let input = "";
for await (const piece of process.stdin) input += piece;
const task = JSON.parse(input);

const plain = (blocks) =>
  blocks.map((block) => (block.content ?? []).map((piece) => piece.text ?? "").join("")).join("\n");

function refused(source) {
  try {
    parse(source);
    return false;
  } catch (error) {
    return error instanceof ExpressionError;
  }
}

process.stdout.write(
  JSON.stringify({
    expressions: task.expressions.map(({ source, where }) => evaluate(parse(source), where)),
    refused: task.refused.map(refused),
    same: task.same.map(({ a, b, symbols }) => same(parse(a), parse(b), symbols)),
    marking: task.marking.map(({ exercise, answer }) => {
      const result = mark(exercise, answer);
      return { ...result, say: result.say.map(plain) };
    }),
  }),
);

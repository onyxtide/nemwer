// Draws formulas with KaTeX and says them in words. Reads a list of {tex, block} from standard input
// and writes a list of {mathml, say} or {error}.

import { createRequire } from "node:module";
import { dirname, join } from "node:path";
import katex from "katex";
import "katex/contrib/mhchem";

const require = createRequire(import.meta.url);
const speech = require("speech-rule-engine");
const words = join(dirname(require.resolve("speech-rule-engine/package.json")), "lib", "mathmaps");

// Links and raw colours don't belong in a lesson: a colour that is right in light mode is wrong in dark mode.
const REFUSED = /\\(href|url|includegraphics|html\w+|color|textcolor|colorbox|fcolorbox)(?![A-Za-z])/;

// Signs that would be read wrongly, and what to say instead.
const INSIDE = String.raw`((?:[^{}]|\{[^{}]*\})*)`;
const SAY = [
  [new RegExp(String.raw`\\braket\{([^|{}]*)\|([^{}]*)\}`, "g"), String.raw`\text{bra }$1\text{ ket }$2`],
  [new RegExp(String.raw`\\(ket|bra)\{${INSIDE}\}`, "g"), String.raw`\text{ $1 }$2`],
  [/(?:\\left)?\|([^|]{1,30}?)(?:\\right)?\\rangle/g, String.raw`\text{ ket }$1`],
  [/(?:\\left)?\\langle([^|]{1,30}?)(?:\\right)?\|/g, String.raw`\text{ bra }$1`],
  [new RegExp(String.raw`\\vec\{${INSIDE}\}`, "g"), String.raw`\text{vector }$1`],
  [new RegExp(String.raw`\\lim_\{${INSIDE}\\to${INSIDE}\}`, "g"), String.raw`\text{the limit as }$1\text{ goes to }$2\text{ of }`],
  [/\\(?:to|rightarrow)(?![A-Za-z])/g, String.raw`\text{ goes to }`],
  [/\\mid(?![A-Za-z])/g, String.raw`\text{ given }`],
  [/\\nabla\s*\\cdot(?![A-Za-z])/g, String.raw`\text{the divergence of }`],
  [/\\nabla\s*\\times(?![A-Za-z])/g, String.raw`\text{the curl of }`],
  [/\\Delta(?![A-Za-z])/g, String.raw`\text{delta }`],
  [/\\(?:mathbf|boldsymbol|bm)(?![A-Za-z])/g, String.raw`\mathrm`],
  [/(\\mathrm\{[^{}/]*)\//g, String.raw`$1\text{ per }`],
];

function draw({ tex, block }) {
  const refused = tex.match(REFUSED);
  if (refused) return { error: `${refused[0]} is not allowed in a formula.` };
  try {
    return { mathml: mathml(tex, block), say: chemistry(tex) ?? say(tex, block) };
  } catch (error) {
    return { error: error.message.replace(/^KaTeX parse error: /, "").replace(/\u0332/g, "") };
  }
}

function mathml(tex, block) {
  const options = { output: "mathml", displayMode: block, throwOnError: true, strict: "ignore", trust: false };
  return katex.renderToString(tex, options).match(/<math[\s\S]*<\/math>/)[0];
}

function say(tex, block) {
  const clear = SAY.reduce((text, [sign, words]) => text.replace(sign, words), tex);
  const math = mathml(clear, block)
    .replace(/<annotation[\s\S]*?<\/annotation>/, "")
    .replaceAll(' mathvariant="normal"', "");
  return speech.toSpeech(multiply(math)).replace(/\s+/g, " ").trim();
}

const ROWS = new Set(["math", "semantics", "mrow", "mstyle", "mpadded", "msqrt", "mtd"]);
const FACTORS = new Set(["mi", "mn", "msup", "msub", "msubsup", "mfrac", "msqrt", "mroot"]);

/** Puts an invisible “times” between a letter and the next factor. Without it, “g t” is read as “g of t”. */
function multiply(math) {
  const open = [];
  let out = "";
  let words = "";
  let afterLetter = false;
  for (const [piece, closing, name] of math.matchAll(/<(\/?)(\w+)[^>]*>|[^<]+/g)) {
    if (!name) {
      words = piece;
    } else if (closing) {
      open.pop();
      afterLetter = name === "mi" && [...words].length === 1 && ROWS.has(open.at(-1));
    } else {
      if (afterLetter && FACTORS.has(name)) out += "<mo>\u2062</mo>";
      afterLetter = false;
      open.push(name);
    }
    out += piece;
  }
  return out;
}

const ARROWS = { "->": "gives", "<=>": "in balance with", "<-": "comes from", "+": "plus" };

/** Chemical formulas are read letter by letter: H2O is “H 2 O”. */
function chemistry(tex) {
  const inside = tex.match(/^\\ce\{([^{}\\$]*)\}$/)?.[1];
  if (inside === undefined) return undefined;
  return inside
    .trim()
    .split(/\s+/)
    .map((part) => ARROWS[part] ?? spell(part))
    .join(" ");
}

function spell(part) {
  return (part.replace(/\^/g, " ").match(/\d+|[A-Za-z]|[+-]|[()[\]]/g) ?? [])
    .map((sign) => ({ "+": "plus", "-": "minus", "(": "open bracket", ")": "close bracket", "[": "open bracket", "]": "close bracket" })[sign] ?? sign)
    .join(" ");
}

let input = "";
for await (const piece of process.stdin) input += piece;
await speech.setupEngine({ locale: "en", domain: "clearspeak", modality: "speech", json: words });
await speech.engineReady();
process.stdout.write(JSON.stringify(JSON.parse(input).map(draw)));

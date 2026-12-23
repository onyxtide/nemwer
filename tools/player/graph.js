// Draws a graph as SVG, at the size and in the colours of all Nemwer figures.

import { evaluate, parse } from "../runtime/expr.js";

const BOX = { left: 52, right: 338, top: 16, bottom: 232 };

const text = (x, y, words, extra = "") => `<text x="${x}" y="${y}" ${extra}>${escape(words)}</text>`;
const escape = (words) => String(words).replace(/[&<>"]/g, (sign) => `&#${sign.charCodeAt(0)};`);

/** A number as a person would write it. */
export function show(value, as = "number") {
  if (value === null || value === undefined) return "–";
  if (as === "percent") return `${tidy(value * 100, 1)}%`;
  const size = Math.abs(value);
  if (size !== 0 && (size >= 1e6 || size < 1e-3)) {
    const power = Math.floor(Math.log10(size));
    return `${tidy(value / 10 ** power, 2)} × 10${[...String(power)].map((sign) => "⁰¹²³⁴⁵⁶⁷⁸⁹"[sign] ?? "⁻").join("")}`;
  }
  return tidy(value, size >= 100 ? 1 : size >= 1 ? 2 : 3);
}

const tidy = (value, digits) => String(Number(value.toFixed(digits))).replace("-", "−");

function ticks(axis) {
  if (axis.scale === "log") {
    const found = [];
    const first = Math.ceil(Math.log10(axis.from) - 1e-9);
    const last = Math.floor(Math.log10(axis.to) + 1e-9);
    const every = Math.max(1, Math.ceil((last - first) / 5));
    for (let power = first; power <= last; power += every) found.push(10 ** power);
    return found;
  }
  const rough = (axis.to - axis.from) / 5;
  const size = 10 ** Math.floor(Math.log10(rough));
  const step = [1, 2, 2.5, 5, 10].map((n) => n * size).find((n) => n >= rough * 0.999);
  const found = [];
  for (let n = Math.ceil(axis.from / step - 1e-9); n * step <= axis.to + step * 1e-9; n++) found.push(n * step);
  return found;
}

function scale(axis, low, high) {
  const log = axis.scale === "log";
  const at = (value) => (log ? Math.log10(value) : value);
  const span = at(axis.to) - at(axis.from);
  return (value) => low + ((at(value) - at(axis.from)) / span) * (high - low);
}

/** `known` holds the values of the controls, for a graph inside an explore exercise. */
export function graph(plot, known = {}) {
  const x = scale(plot.x, BOX.left, BOX.right);
  const y = scale(plot.y, BOX.bottom, BOX.top);
  const inside = (value) => value !== null && value >= Math.min(plot.y.from, plot.y.to) - 1e-9 && value <= Math.max(plot.y.from, plot.y.to) + 1e-9;
  const out = [];
  for (const value of ticks(plot.x)) {
    out.push(`<line class="grid" x1="${x(value)}" x2="${x(value)}" y1="${BOX.top}" y2="${BOX.bottom}"/>`);
    out.push(text(x(value), BOX.bottom + 18, show(value, plot.x.as), 'class="soft" text-anchor="middle"'));
  }
  for (const value of ticks(plot.y)) {
    out.push(`<line class="grid" x1="${BOX.left}" x2="${BOX.right}" y1="${y(value)}" y2="${y(value)}"/>`);
    out.push(text(BOX.left - 6, y(value) + 5, show(value, plot.y.as), 'class="soft" text-anchor="end"'));
  }
  out.push(`<path class="axis" d="M${BOX.left} ${BOX.top}V${BOX.bottom}H${BOX.right}"/>`);
  out.push(text(BOX.right, BOX.bottom + 38, plot.x.label, 'text-anchor="end"'));

  const dashes = ["", "7 5", "2 5", "10 4 2 4"];
  const labels = [];
  (plot.curves ?? []).forEach((curve, n) => {
    const tree = parse(curve.y);
    const log = plot.x.scale === "log";
    let path = "";
    let drawing = false;
    let end = null;
    for (let i = 0; i <= 160; i++) {
      const share = i / 160;
      const at = log ? plot.x.from * (plot.x.to / plot.x.from) ** share : plot.x.from + (plot.x.to - plot.x.from) * share;
      const value = evaluate(tree, { ...known, x: at });
      if (inside(value)) {
        path += `${drawing ? "L" : "M"}${x(at).toFixed(1)} ${y(value).toFixed(1)}`;
        drawing = true;
        end = [x(at), y(value)];
      } else drawing = false;
    }
    // a second sign besides the colour: every curve has its own dashes and its name at the end
    out.push(`<path class="curve" d="${path}" stroke="var(--nw-${curve.colour ?? "blue"})" stroke-dasharray="${dashes[n]}"/>`);
    if (end) labels.push({ words: curve.label, y: end[1] });
  });
  labels.sort((a, b) => a.y - b.y);
  labels.forEach((label, n) => {
    const above = label.y > BOX.top + 24 ? label.y - 8 : label.y + 20;
    label.at = n && above - labels[n - 1].at < 17 ? labels[n - 1].at + 17 : above;
    out.push(text(BOX.right - 4, label.at, label.words, 'class="name" text-anchor="end"'));
  });

  for (const point of plot.points ?? []) {
    const at = evaluate(parse(point.x), known);
    const value = evaluate(parse(point.y), known);
    if (at === null || !inside(value) || at < plot.x.from || at > plot.x.to) continue;
    out.push(`<circle class="point" cx="${x(at)}" cy="${y(value)}" r="6"/>`);
    if (point.label) out.push(text(x(at) + 10, y(value) - 8, point.label));
  }
  return `<svg class="graph" viewBox="0 0 350 280" role="img" aria-label="${escape(plot.alt)}">${out.join("")}</svg>`;
}

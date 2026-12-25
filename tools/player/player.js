// Plays a lesson in a browser, for authors and reviewers. The app has its own design; this page only shows that
// a lesson works. It uses the same marking as the app, and everything works by touch, keyboard and screen reader.

import { exploreValues, mark } from "../runtime/mark.js";
import { evaluate, parse } from "../runtime/expr.js";
import { graph, show } from "./graph.js";
import { otherReplies, replies } from "./replies.js";
import { howReady, solidFigure } from "./solid.js";

const DATA = JSON.parse(document.getElementById("lesson").textContent);
const lesson = DATA.lesson;
const FILES = DATA.files; // drawings as text, everything else as data addresses
const page = document.getElementById("page");
const done = new Map(); // step id: {first, right}
let at = 0;

// --- small helpers --------------------------------------------------------------------------------

function h(tag, props = {}, ...children) {
  const node = document.createElement(tag);
  for (const [name, value] of Object.entries(props)) {
    if (name.startsWith("on")) node.addEventListener(name.slice(2), value);
    else if (name === "class") node.className = value;
    else if (typeof value === "boolean" && !name.startsWith("aria")) node.toggleAttribute(name, value);
    else node.setAttribute(name, value);
  }
  node.append(...children.flat().filter((child) => child !== null && child !== undefined && child !== false));
  return node;
}

function drawn(markup) {
  const box = h("div");
  box.innerHTML = markup;
  return box.firstElementChild;
}

function shuffled(list, sorted) {
  const places = list.map((_, n) => n);
  do {
    for (let i = places.length - 1; i > 0; i--) {
      const j = Math.floor(Math.random() * (i + 1));
      [places[i], places[j]] = [places[j], places[i]];
    }
  } while (sorted === false && places.length > 1 && places.every((place, n) => place === n));
  return places;
}

// --- texts ----------------------------------------------------------------------------------------

function piece(item) {
  switch (item.type) {
    case "text":
      return item.text;
    case "strong":
      return h("strong", {}, item.content.map(piece));
    case "emphasis":
      return h("em", {}, item.content.map(piece));
    case "maths":
      return h("span", { role: "math", "aria-label": item.say }, drawn(item.mathml));
    case "cite":
      return h("a", { class: "cite", href: `#source-${item.source}`, "aria-label": `Source ${item.source}`, onclick: openSource }, String(item.source));
    case "term": {
      const term = lesson.terms[item.term];
      const open = (event) => explain(event.currentTarget, term);
      const press = (event) => {
        if (event.key !== "Enter" && event.key !== " ") return;
        event.preventDefault();
        open(event);
      };
      // a real button never breaks over two lines, and a term can be long
      return h("span", { class: "term", role: "button", tabindex: "0", "aria-expanded": "false", onclick: open, onkeydown: press }, item.text);
    }
    default:
      return "";
  }
}

/** A line of text. Two pieces of evidence from the same source, side by side, show its number once. */
function pieces(list) {
  return list.filter((item, n) => item.type !== "cite" || list[n - 1]?.type !== "cite" || list[n - 1].source !== item.source).map(piece);
}

function blocks(list) {
  return (list ?? []).map((block) => {
    if (block.type === "formula") return h("p", { class: "formula", role: "math", "aria-label": block.say }, drawn(block.mathml));
    if (block.type === "list") return h("ul", {}, block.items.map((item) => h("li", {}, pieces(item))));
    return h("p", {}, pieces(block.content));
  });
}

const inline = (list) => (list ?? []).flatMap((block) => pieces(block.content ?? []));

function explain(button, term) {
  const open = button.getAttribute("aria-expanded") === "true";
  if (open) button.meaning.remove();
  else {
    button.meaning = h("span", { class: "meaning", role: "note" }, h("strong", {}, term.term), ": ", inline(term.means));
    button.closest("p, li, td").append(button.meaning);
  }
  button.setAttribute("aria-expanded", String(!open));
}

function openSource(event) {
  event.preventDefault();
  const box = document.getElementById("sources");
  box.open = true;
  const row = document.getElementById(event.currentTarget.getAttribute("href").slice(1));
  row.scrollIntoView({ block: "center" });
  row.focus();
}

// --- pictures -------------------------------------------------------------------------------------

function picture(item) {
  const content = FILES[item.file];
  const svg = item.file.endsWith(".svg") && content ? drawn(content) : null;
  if (!svg) return h("img", { src: content ?? "", alt: item.alt });
  svg.setAttribute("role", "img");
  svg.setAttribute("aria-label", item.alt);
  svg.querySelector("title")?.remove();
  return svg;
}

function caption(item) {
  return item.caption ? h("figcaption", {}, inline(item.caption)) : null;
}

/** The credit of a picture, with the words that its owner asks for left exactly as they are. */
function credit(item) {
  if (!item.credit) return null;
  const source = lesson.sources.find((one) => one.number === item.credit.source);
  return h("p", { class: "credit" }, [`${source.title}.`, item.credit.changes, item.credit.credit_line].filter(Boolean).join(" "));
}

function visual(item) {
  if (item.type === "image") return h("figure", {}, picture(item), caption(item), credit(item));
  if (item.type === "graph") return h("figure", {}, drawn(graph(item)), caption(item));
  if (item.type === "table") {
    const head = h("tr", {}, item.columns.map((cell) => h("th", { scope: "col" }, cell)));
    const rows = item.rows.map((row) => h("tr", {}, row.map((cell) => h("td", {}, inline(cell)))));
    return h("figure", {}, h("table", {}, h("thead", {}, head), h("tbody", {}, rows)), caption(item));
  }
  return model(item);
}

function model(item) {
  if (!item.poster || !FILES[item.poster]) return h("figure", { class: "waiting" }, h("p", {}, `The 3D model “${item.model}” is not in the library yet.`), caption(item));
  const flat = h("img", { src: FILES[item.poster], alt: item.alt });
  const place = h("div", { class: "solid" });
  const button = h("button", { type: "button", class: "quiet" });
  const words = { flat: "Turn it in 3D", loading: "One moment…", solid: "Back to the picture", failed: "Try again" };
  const change = (state) => {
    button.hidden = state === "never"; // the picture shows the same
    button.textContent = words[state] ?? "";
    flat.classList.toggle("away", state === "solid");
  };
  let figure;
  const made = () =>
    (figure ??= solidFigure({
      place,
      file: address(FILES[item.file]),
      room: `${address(FILES["room.hdr"])}#.hdr`, // the viewer goes by the end of the name
      alt: item.alt,
      view: item.view,
      animation: item.animation,
      still: matchMedia("(prefers-reduced-motion: reduce)").matches,
      library: () => customElements.whenDefined("model-viewer"),
      change,
    }));
  button.addEventListener("click", () => (button.textContent === words.solid ? made().hide() : made().show()));
  change("flat");
  if (howReady(navigator) === "all") setTimeout(() => place.isConnected && made().prepare(), 800);
  const note = item.not_to_scale ? h("p", { class: "note" }, item.not_to_scale) : null;
  return h("figure", {}, h("div", { class: "model" }, flat, place), button, note, caption(item));
}

/** A file as a blob: address. Some sites that show this page don't let a script load data: addresses. */
function address(file) {
  const [, type, content] = file.match(/^data:([^;]+);base64,(.*)$/);
  return URL.createObjectURL(new Blob([Uint8Array.from(atob(content), (sign) => sign.charCodeAt(0))], { type }));
}

function analogy(item) {
  const rows = item.stands_for.map((row) => h("tr", {}, h("td", {}, inline(row.here)), h("td", {}, inline(row.means))));
  const head = h("tr", {}, h("th", { scope: "col" }, "In the picture"), h("th", { scope: "col" }, "It stands for"));
  return h("section", { class: "analogy" }, h("h3", {}, inline(item.picture)), h("table", {}, h("thead", {}, head), h("tbody", {}, rows)), h("p", {}, h("strong", {}, "Where it stops working: "), inline(item.stops_working)));
}

// --- exercises ------------------------------------------------------------------------------------
// Each type returns its fields, a function that reads the answer (undefined while it is not complete) and,
// if single parts can be right or wrong, a function that shows which. With `own`, each part has its own
// explanation, which then stands next to it.

const TYPES = {
  choice(exercise) {
    const many = exercise.pick === "many";
    const order = exercise.keep_order ? exercise.options.map((_, n) => n) : shuffled(exercise.options);
    const inputs = [];
    const rows = order.map((n) => {
      const option = exercise.options[n];
      const input = h("input", { type: many ? "checkbox" : "radio", name: "option", value: n });
      inputs.push(input);
      return h("label", { class: "pick" }, input, h("span", {}, option.picture ? picture(option.picture) : inline(option.text)));
    });
    return {
      fields: h("div", { class: "picks" }, rows),
      read: () => {
        const picked = inputs.filter((input) => input.checked).map((input) => Number(input.value));
        return picked.length ? picked : undefined;
      },
    };
  },

  predict(exercise) {
    const signs = { up: "↑ Up", same: "→ Same", down: "↓ Down" };
    const rows = exercise.items.map((item, n) =>
      h("fieldset", { class: "row" }, h("legend", {}, inline(item.text)), h("div", { class: "switch" }, Object.entries(signs).map(([value, words]) => h("label", {}, h("input", { type: "radio", name: `item-${n}`, value }), h("span", {}, words))))),
    );
    const read = () => {
      const picked = rows.map((row) => row.querySelector("input:checked")?.value);
      return picked.every(Boolean) ? picked : undefined;
    };
    return { fields: [h("p", { class: "change" }, inline(exercise.change)), ...rows], read, own: true, parts: (right, say) => rows.forEach((row, n) => signal(row, right[n], say[n])) };
  },

  number(exercise) {
    const input = h("input", { type: "text", inputmode: "decimal", autocomplete: "off", "aria-label": "Your number" });
    const read = () => {
      const words = input.value.trim().replace(",", ".").replace("−", "-");
      return words && Number.isFinite(Number(words)) ? Number(words) : undefined;
    };
    return { fields: h("div", { class: "entry" }, input, exercise.unit ? h("span", {}, exercise.unit) : null), read };
  },

  formula(exercise) {
    const input = h("input", { type: "text", autocomplete: "off", autocapitalize: "off", spellcheck: "false", "aria-label": "Your formula" });
    const insert = (words) => {
      const [from, to] = [input.selectionStart, input.selectionEnd];
      input.setRangeText(words, from, to, "end");
      input.focus();
      input.dispatchEvent(new Event("input", { bubbles: true }));
    };
    const keys = [...Object.keys(exercise.symbols), "+", "-", "*", "/", "^", "(", ")", "sqrt("];
    const symbols = Object.entries(exercise.symbols).map(([name, symbol]) => h("li", {}, h("strong", {}, name), `: ${symbol.means}`));
    const read = () => {
      try {
        parse(input.value);
        return input.value;
      } catch {
        return undefined;
      }
    };
    return { fields: [h("div", { class: "entry wide" }, input), h("div", { class: "keys" }, keys.map((key) => h("button", { type: "button", onclick: () => insert(key) }, key))), h("ul", { class: "symbols" }, symbols)], read };
  },

  fill(exercise) {
    const placed = exercise.gaps.map(() => null);
    const order = exercise.tiles.map((_, n) => n).sort((a, b) => exercise.tiles[a].localeCompare(exercise.tiles[b]));
    const gapButtons = placed.map((_, n) => h("button", { type: "button", class: "gap", onclick: () => put(n, null) }));
    const tiles = order.map((n) => h("button", { type: "button", class: "tile", onclick: () => put(placed.indexOf(null), n) }, exercise.tiles[n]));
    const put = (gap, tile) => {
      if (gap < 0) return;
      placed[gap] = tile;
      update();
    };
    const update = () => {
      gapButtons.forEach((button, n) => {
        button.textContent = placed[n] === null ? "\u2003\u2003\u2003" : exercise.tiles[placed[n]];
        button.setAttribute("aria-label", placed[n] === null ? `Gap ${n + 1}, empty` : `Gap ${n + 1}: ${exercise.tiles[placed[n]]}. Press to take it out`);
      });
      tiles.forEach((button, n) => (button.disabled = placed.includes(order[n])));
      gapButtons[0].dispatchEvent(new Event("change", { bubbles: true }));
    };
    const text = exercise.text.map((block) => h("p", { class: "gaps" }, block.content.map((item) => (item.type === "gap" ? gapButtons[item.index] : piece(item)))));
    update();
    return { fields: [...text, h("div", { class: "tiles" }, tiles)], read: () => (placed.includes(null) ? undefined : placed.map((n) => exercise.tiles[n])), parts: (right) => gapButtons.forEach((button, n) => signal(button, right[n])) };
  },

  order(exercise) {
    const places = shuffled(exercise.items, false);
    let touched = false;
    const list = h("ol", { class: "order" });
    const move = (from, to) => {
      [places[from], places[to]] = [places[to], places[from]];
      touched = true;
      update();
      list.children[to].querySelector(`button[data-way="${to < from ? "up" : "down"}"]:not(:disabled)`)?.focus();
      list.dispatchEvent(new Event("change", { bubbles: true }));
    };
    const update = () =>
      list.replaceChildren(
        ...places.map((n, place) =>
          h("li", { "data-item": n }, h("span", {}, inline(exercise.items[n].text)), h("button", { type: "button", "data-way": "up", "aria-label": "Move up", disabled: place === 0, onclick: () => move(place, place - 1) }, "↑"), h("button", { type: "button", "data-way": "down", "aria-label": "Move down", disabled: place === places.length - 1, onclick: () => move(place, place + 1) }, "↓")),
        ),
      );
    update();
    const ends = exercise.ends;
    return { fields: [ends ? h("p", { class: "note" }, `First: ${plain(ends.first)}`) : null, list, ends ? h("p", { class: "note" }, `Last: ${plain(ends.last)}`) : null], read: () => (touched ? [...places] : undefined), parts: (right) => [...list.children].forEach((row, n) => signal(row, right[n])) };
  },

  sort(exercise) {
    const items = exercise.groups.flatMap((group, g) => group.items.map((item) => ({ ...item, group: g })));
    const order = shuffled(items);
    const rows = [];
    for (const n of order) {
      rows[n] = h("fieldset", { class: "row" }, h("legend", {}, inline(items[n].text)), h("div", { class: "switch" }, exercise.groups.map((group, g) => h("label", {}, h("input", { type: "radio", name: `item-${n}`, value: g }), h("span", {}, plain(group.name))))));
    }
    const read = () => {
      const picked = rows.map((row) => row.querySelector("input:checked")?.value);
      if (picked.some((value) => value === undefined)) return undefined;
      return exercise.groups.map((_, g) => items.filter((_, n) => Number(picked[n]) === g).map((item) => item.key));
    };
    return { fields: order.map((n) => rows[n]), read, own: true, parts: (right, say) => rows.forEach((row, n) => signal(row, right[n], say[n])) };
  },

  label(exercise) {
    const drawing = picture(exercise.figure);
    exercise.places.forEach((place, n) => number(drawing, place.part, n + 1));
    const names = [...exercise.places.map((place) => place.name), ...(exercise.extra ?? [])].sort((a, b) => a.localeCompare(b));
    const rows = exercise.places.map((place, n) => h("label", { class: "place" }, h("span", {}, h("strong", {}, `${n + 1} `), place.find), h("select", {}, h("option", { value: "" }, "Choose a name"), names.map((name) => h("option", {}, name)))));
    const read = () => {
      const picked = rows.map((row) => row.querySelector("select").value);
      return picked.every(Boolean) ? picked : undefined;
    };
    return { fields: [h("figure", {}, drawing), ...rows], read, parts: (right) => rows.forEach((row, n) => signal(row, right[n])) };
  },

  spot(exercise) {
    const figure = exercise.figure ? picture(exercise.figure) : null;
    const parts = exercise.lines ?? exercise.places;
    if (figure) parts.forEach((place, n) => number(figure, place.part, n + 1));
    const rows = parts.map((part, n) => h("label", { class: "pick" }, h("input", { type: "radio", name: "option", value: n }), h("span", {}, figure ? `${n + 1}. ${part.find}` : inline(part.text))));
    const box = h("div", { class: "picks" }, rows);
    return { fields: [figure ? h("figure", {}, figure) : null, box], read: () => { const picked = box.querySelector("input:checked"); return picked ? Number(picked.value) : undefined; } };
  },

  explore(exercise) {
    const now = Object.fromEntries(exercise.controls.map((control) => [control.id, control.start]));
    let touched = false;
    const picture = h("figure", { class: "live" });
    const readouts = h("dl", { class: "readouts" });
    const update = () => {
      const known = exploreValues(exercise, now);
      if (exercise.graph) picture.replaceChildren(drawn(graph(exercise.graph, known)));
      readouts.replaceChildren(...exercise.readouts.map((item) => h("div", {}, h("dt", {}, item.label), h("dd", {}, withUnit(show(evaluate(parse(item.value), known), item.as), item.unit)))));
    };
    const sliders = exercise.controls.map((control) => {
      const value = h("output", {}, withUnit(show(control.start), control.unit));
      const input = h("input", { type: "range", min: control.from, max: control.to, step: control.step, value: control.start, oninput: () => {
        now[control.id] = Number(input.value);
        value.textContent = withUnit(show(now[control.id]), control.unit);
        input.setAttribute("aria-valuetext", value.textContent);
        touched = true;
        update();
      } });
      return h("label", { class: "slider" }, h("span", {}, control.label, " ", value), input);
    });
    update();
    return { fields: [exercise.graph ? picture : null, readouts, ...sliders], read: () => (touched ? { ...now } : undefined) };
  },
};

const plain = (words) => (typeof words === "string" ? words : words.flatMap((block) => (block.content ?? []).map((item) => item.text ?? "")).join(""));

function signal(node, right, say) {
  node.classList.toggle("right", right === true);
  node.classList.toggle("wrong", right === false);
  node.querySelector(".because")?.remove();
  if (say) node.append(h("div", { class: "because" }, blocks(say)));
}

const withUnit = (value, unit) => (unit ? `${value}${["%", "°"].includes(unit) ? "" : " "}${unit}` : value);

/** Puts a number on a part of a drawing. */
function number(svg, part, n) {
  requestAnimationFrame(() => {
    const target = svg.querySelector(`#${CSS.escape(part)}`);
    if (!target) return;
    const box = target.getBBox();
    const [x, y] = [box.x + box.width / 2, box.y + box.height / 2];
    svg.append(drawn(`<svg><g class="marker"><circle cx="${x}" cy="${y}" r="12"/><text x="${x}" y="${y + 5}" text-anchor="middle">${n}</text></g></svg>`).firstElementChild);
  });
}

function exercise(step) {
  const item = step.exercise;
  const type = TYPES[item.type](item);
  const result = h("div", { class: "result", role: "status" });
  const check = h("button", { type: "submit", class: "main", disabled: true }, "Check");
  const hints = [...(item.hints ?? [])];
  const hintBox = h("div", { class: "hints" });
  const hint = h("button", { type: "button", class: "quiet", onclick: () => {
    hintBox.append(...blocks(hints.shift()));
    if (!hints.length) hint.remove();
  } }, "Hint");
  const form = h(
    "form",
    {
      class: "exercise",
      onsubmit: (event) => {
        event.preventDefault();
        const answer = type.read();
        if (answer === undefined) return;
        const found = mark(item, answer);
        if (!done.has(step.id)) done.set(step.id, { first: found.right });
        done.get(step.id).right = found.right;
        type.parts?.(found.parts ?? [], found.say);
        const title = found.right ? "Right" : found.missing ? "Right so far, but something is missing" : "Not yet";
        result.className = `result ${found.right ? "yes" : "no"}`;
        const rest = found.right ? otherReplies(item, answer) : [];
        result.replaceChildren(
          h("strong", {}, title),
          ...(type.own ? [] : replies(item, answer, found).flatMap((words) => blocks(words))),
          ...(rest.length ? [h("details", {}, h("summary", {}, "Why not the others?"), h("ul", {}, rest.map((words) => h("li", {}, blocks(words)))))] : []),
        );
        progress();
      },
      // `change` for buttons and pickers, `input` for typing
      oninput: () => (check.disabled = type.read() === undefined),
      onchange: () => (check.disabled = type.read() === undefined),
    },
    h("div", { class: "ask" }, blocks(item.ask)),
    type.fields,
    h("div", { class: "buttons" }, check, hints.length ? hint : null),
    hintBox,
    result,
  );
  return form;
}

// --- the lesson -----------------------------------------------------------------------------------

function step(item) {
  const signs = [item.challenge ? "Challenge" : null, item.unsettled ? "Still open" : null].filter(Boolean);
  return h("article", {}, signs.map((words) => h("p", { class: "sign" }, words)), h("h2", { tabindex: "-1" }, item.title), blocks(item.text), item.visual ? visual(item.visual) : null, item.analogy ? analogy(item.analogy) : null, item.exercise ? exercise(item) : null);
}

function ending() {
  const graded = lesson.steps.filter((item) => item.exercise);
  const first = graded.filter((item) => done.get(item.id)?.first).length;
  const cards = lesson.cards.map((card) => h("details", { class: "card" }, h("summary", {}, inline(card.ask)), blocks(card.answer)));
  return h(
    "article",
    {},
    h("h2", { tabindex: "-1" }, "What to take with you"),
    h("ul", { class: "recap" }, lesson.recap.map((words) => h("li", {}, inline(words)))),
    h("p", { class: "note" }, `Right on the first try: ${first} of ${graded.length}.`),
    cards.length ? h("h3", {}, "For your reviews") : null,
    cards,
  );
}

const steps = document.getElementById("steps");
const buttons = [...lesson.steps, { id: "end", title: "What to take with you" }].map((item, n) =>
  h("button", { type: "button", "aria-label": `${n + 1}. ${item.title}`, title: item.title, onclick: () => go(n) }),
);
steps.append(...buttons);

function progress() {
  buttons.forEach((button, n) => {
    const item = lesson.steps[n];
    button.classList.toggle("done", item ? (item.exercise ? done.get(item.id)?.right === true : n < at) : false);
    if (n === at) button.setAttribute("aria-current", "step");
    else button.removeAttribute("aria-current");
  });
}

function go(n, focus = true) {
  at = Math.max(0, Math.min(n, lesson.steps.length));
  const last = at === lesson.steps.length;
  const back = h("button", { type: "button", class: "quiet", disabled: at === 0, onclick: () => go(at - 1) }, "Back");
  const next = h("button", { type: "button", class: "main", disabled: last, onclick: () => go(at + 1) }, "Continue");
  const credits = lesson.credit_lines.map((line) => h("p", { class: "credit" }, line));
  page.replaceChildren(last ? ending() : step(lesson.steps[at]), ...credits, h("nav", { class: "buttons", "aria-label": "Steps" }, back, next));
  history.replaceState(null, "", `#${last ? "end" : lesson.steps[at].id}`);
  progress();
  if (focus) {
    window.scrollTo({ top: 0 });
    page.querySelector("h2").focus({ preventScroll: true });
  }
}

function sources() {
  const rows = lesson.sources.map((source) => {
    const names = source.authors.join(", ") + (source.et_al ? " and others" : "");
    const facts = [names, source.year, source.journal ?? source.institution].filter(Boolean).join(". ");
    const evidence = source.evidence.map((item) => h("li", {}, h("em", {}, item.where), " ", inline(item.says)));
    const adapted = source.adapted ? h("p", {}, h("strong", {}, "Adapted: "), `${source.adapted.parts}. ${source.adapted.changes}`) : null;
    const link = h("a", { href: source.link, rel: "noopener", target: "_blank" }, source.title);
    return h("li", { id: `source-${source.number}`, tabindex: "-1", value: source.number }, link, `. ${facts}. ${source.licence.replace("LicenseRef-", "").replaceAll("-", " ")}.`, adapted, evidence.length ? h("ul", {}, evidence) : null);
  });
  document.getElementById("source-list").append(...rows);
}

sources();
document.getElementById("look").addEventListener("click", () => {
  const { dataset } = document.documentElement;
  dataset.look = dataset.look === "light" ? "dark" : "light";
});
window.addEventListener("hashchange", () => {
  const n = lesson.steps.findIndex((item) => `#${item.id}` === location.hash);
  if (n >= 0) go(n);
});
const start = lesson.steps.findIndex((item) => `#${item.id}` === location.hash);
go(location.hash === "#end" ? lesson.steps.length : Math.max(0, start), false);

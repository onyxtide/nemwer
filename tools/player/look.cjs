// Plays a lesson from start to end in a browser, answers every exercise correctly and takes pictures.
//
//   node tools/player/look.cjs page.html folder [--light] [--width 320]
//
// It prints what it found as JSON: whether each right answer was accepted, whether 3D models open, what sticks
// out of the page, and what is too small to tap. The pictures show four steps side by side, to look through
// quickly. A step with a 3D model is there twice: with its picture, and with the model itself.

const fs = require("node:fs");
const path = require("node:path");
const { chromium } = require("playwright");

const [file, folder] = process.argv.slice(2);
const look = process.argv.includes("--light") ? "light" : "dark";
const width = process.argv.includes("--width") ? Number(process.argv[process.argv.indexOf("--width") + 1]) : 390;

// one function for each type: it gives the right answer the way a learner would
const SOLVE = {
  async choice(form, exercise) {
    for (const [n, option] of exercise.options.entries()) if (option.correct) await form.locator(`input[value="${n}"]`).check();
  },
  async predict(form, exercise) {
    for (const [n, item] of exercise.items.entries()) await form.locator(`input[name="item-${n}"][value="${item.goes}"]`).check({ force: true });
  },
  async number(form, exercise) {
    await form.locator("input").fill(String(exercise.answer).replace(".", ","));
  },
  async formula(form, exercise) {
    await form.locator("input").fill(exercise.answer);
  },
  async fill(form, exercise) {
    for (const word of exercise.gaps) await form.locator(".tile", { hasText: new RegExp(`^${escape(word)}$`) }).click();
  },
  async order(form, exercise) {
    const rows = form.locator(".order li");
    for (let place = 0; place < exercise.items.length; place++) {
      const now = await rows.evaluateAll((list) => list.map((row) => Number(row.dataset.item)));
      for (let at = now.indexOf(place); at > place; at--) await rows.nth(at).getByRole("button", { name: "Move up" }).click();
    }
    // the form only counts as filled in once something has moved
    if (await form.locator("button.main").isDisabled()) {
      await rows.nth(0).getByRole("button", { name: "Move down" }).click();
      await rows.nth(1).getByRole("button", { name: "Move up" }).click();
    }
  },
  async sort(form, exercise) {
    let n = 0;
    for (const [g, group] of exercise.groups.entries()) for (const _ of group.items) await form.locator(`input[name="item-${n++}"][value="${g}"]`).check({ force: true });
  },
  async label(form, exercise) {
    for (const [n, place] of exercise.places.entries()) await form.locator("select").nth(n).selectOption(place.name);
  },
  async spot(form, exercise) {
    await form.locator(`input[value="${(exercise.lines ?? exercise.places).findIndex((part) => part.correct)}"]`).check();
  },
  async explore(form, exercise) {
    for (const [n, control] of exercise.controls.entries()) await form.locator('input[type="range"]').nth(n).fill(String(exercise.solution[control.id]));
  },
};

const escape = (word) => word.replace(/[.*+?^${}()|[\]\\]/g, "\\$&");

/** What sticks out at the side, and which controls are too small for a finger. */
function measure() {
  const limit = document.documentElement.clientWidth + 1;
  const name = (node) => `${node.tagName.toLowerCase()}${node.className ? `.${node.className}` : ""}: ${node.textContent.trim().slice(0, 40)}`;
  const outside = [...document.querySelectorAll("body *")].filter((node) => !node.closest("svg, .formula") && node.getBoundingClientRect().right > limit);
  const controls = document.querySelectorAll("main button, main select, main .pick, main .switch label, main input[type=text], main input[type=range]");
  const small = [...controls].filter((node) => node.getBoundingClientRect().height < 40);
  return { sticks_out: outside.map(name), small: small.map(name), changing: document.getAnimations().length };
}

/** Waits until no colour is changing any more, so that a picture shows the page as the learner sees it. */
const rest = (page) => page.evaluate(() => Promise.allSettled(document.getAnimations().map((one) => one.finished)).then(() => {}));

/** Turns a picture into its 3D model, and waits until it is there. */
async function open3D(page) {
  const button = page.getByRole("button", { name: "Turn it in 3D" });
  if (!(await button.count())) return null;
  await page.evaluate(() => {
    window.model = new Promise((done) => {
      const tell = (word) => (event) => event.target.localName === "model-viewer" && done(word);
      document.addEventListener("load", tell("opened"), true);
      document.addEventListener("error", tell("failed"), true);
      setTimeout(done, 30_000, "too slow");
    });
  });
  await button.click();
  const model = await page.evaluate(() => window.model);
  await page.waitForTimeout(500); // the picture fades out
  return model;
}

async function main() {
  fs.mkdirSync(folder, { recursive: true });
  const browser = await chromium.launch();
  const page = await browser.newPage({ viewport: { width, height: 800 } });
  const problems = [];
  page.on("console", (message) => message.type() === "error" && problems.push(message.text()));
  page.on("pageerror", (error) => problems.push(String(error)));
  await page.goto(`file://${path.resolve(file)}`);
  if (look === "light") await page.locator("#theme").click();
  const lesson = await page.evaluate(() => JSON.parse(document.getElementById("lesson").textContent).lesson);

  const steps = [];
  const shots = [];
  for (let n = 0; n <= lesson.steps.length; n++) {
    const step = lesson.steps[n] ?? { id: "end" };
    await page.locator("#steps button").nth(n).click();
    const found = { step: step.id, type: step.exercise?.type ?? null, right: null };
    if (step.exercise) {
      const form = page.locator("form");
      await SOLVE[step.exercise.type](form, step.exercise);
      await form.locator("button[type=submit]").click();
      found.right = (await form.locator(".result.yes").count()) === 1;
    }
    await rest(page);
    Object.assign(found, await page.evaluate(measure));
    shots.push(await page.screenshot({ fullPage: true }));
    const height = () => page.evaluate(() => document.querySelector("main").getBoundingClientRect().height);
    const before = await height();
    found.model = await open3D(page);
    if (found.model) {
      found.moved = Math.abs((await height()) - before);
      shots.push(await page.screenshot({ fullPage: true }));
    }
    steps.push(found);
  }

  const pictures = [];
  for (let n = 0; n < shots.length; n += 4) {
    const images = shots.slice(n, n + 4).map((shot) => `<img src="data:image/png;base64,${shot.toString("base64")}">`);
    const sheet = await browser.newPage({ viewport: { width: 4 * (width + 12), height: 800 } });
    await sheet.setContent(`<body style="margin:0;display:flex;gap:12px;align-items:start;background:#888">${images.join("")}`);
    const name = path.join(folder, `${look}-${width}-${n / 4 + 1}.png`);
    await sheet.screenshot({ path: name, fullPage: true });
    await sheet.close();
    pictures.push(name);
  }
  await browser.close();
  console.log(JSON.stringify({ steps, problems, pictures }, null, 1));
}

main().catch((error) => {
  console.error(error);
  process.exit(1);
});

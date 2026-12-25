// Lets a figure of the 3D library take the place of its picture. The website, the app and the test page all use it.
//
// Three things make that smooth. The figure is loaded and drawn once behind the picture, before anybody asks for it.
// It starts at the place from which the picture was taken, in the same light. And once it is there it stays, so that
// going back and forth costs nothing.

/**
 * How much to get ready before anybody asks: "all", only the "files", or "nothing" for those who save their data.
 * @param {{ deviceMemory?: number, hardwareConcurrency?: number, connection?: { saveData?: boolean, effectiveType?: string } }} device
 */
export function howReady({ deviceMemory = 8, hardwareConcurrency = 8, connection } = {}) {
  if (connection?.saveData || /2g/.test(connection?.effectiveType)) return "nothing";
  return deviceMemory >= 4 && hardwareConcurrency >= 4 ? "all" : "files"; // drawing it once can stop a slow phone for a second
}

let draws;
/** Whether this browser can draw in 3D. Some can't, for example with an old graphics chip. */
export const canDraw = () => (draws ??= Boolean(document.createElement("canvas").getContext("webgl2")));

const frame = () => new Promise((done) => requestAnimationFrame(done));

/**
 * `place` is an empty element that covers the picture. `library` loads <model-viewer>, and `view` is where the picture
 * was taken from (docs/app-data.md). `change` hears what there is to see: "flat", "loading", "solid", "failed",
 * or "never" in a browser that can't draw in 3D.
 * An `animation` runs once when the figure is shown. With a `moment`, in seconds, the figure stands at that moment
 * of the animation instead, and only moves when `move` says so.
 * @param {{ place: HTMLElement, file: string, alt: string, room?: string, view?: { orbit: number[], target: number[], field: number }, animation?: string, moment?: number, still?: boolean, library: () => Promise<unknown>, change?: (state: any) => void, can?: () => boolean, patience?: number }} options
 */
export function solidFigure({ place, file, alt, room, view, animation, moment, still = false, library, change = () => {}, can = canDraw, patience = 30_000 }) {
  let state = "flat";
  let viewer = null;
  let making = null;
  let closed = false;
  let at = moment; // where in the animation it stands
  let goal = moment; // and where it is going
  let moving = 0;

  const stand = (time) => {
    at = time;
    if (viewer) viewer.currentTime = time;
  };

  const turn = (next) => {
    if (closed) return;
    state = next;
    place.dataset.solid = String(next === "solid");
    if (viewer) viewer.inert = next !== "solid";
    change(next);
  };

  const make = async () => {
    await library();
    if (closed) return;
    viewer = document.createElement("model-viewer");
    const settings = {
      src: file,
      alt,
      loading: "eager",
      "camera-controls": "",
      "touch-action": "pan-y",
      "interaction-prompt": "none",
      ...(room && { "environment-image": room }),
      ...(animation && { "animation-name": animation }),
      ...(view && {
        "camera-orbit": `${view.orbit[0]}deg ${view.orbit[1]}deg ${view.orbit[2]}m`,
        "max-camera-orbit": `auto auto ${view.orbit[2] * 1.4}m`,
        "camera-target": view.target.map((part) => `${part}m`).join(" "),
        "field-of-view": `${view.field}deg`,
      }),
    };
    for (const [name, value] of Object.entries(settings)) viewer.setAttribute(name, value);
    viewer.inert = true;
    const loaded = new Promise((done, failed) => {
      viewer.addEventListener("load", done, { once: true });
      viewer.addEventListener("error", failed, { once: true });
      setTimeout(failed, patience);
    });
    place.append(viewer);
    await loaded;
    if (at !== undefined) stand(at);
    await frame(); // the first frame is by far the slowest, so it is drawn behind the picture
    await frame();
  };

  const ready = () =>
    (making ??= make().catch((problem) => {
      viewer?.remove();
      viewer = making = null;
      throw problem ?? new Error("The figure could not be loaded.");
    }));

  return {
    /** Gets it ready behind the picture, or only its files (howReady). When that fails nobody has asked for it yet, so nothing is said. */
    async prepare(much = "all") {
      if (closed || much === "nothing") return;
      if (!can()) return turn("never");
      await (much === "all" ? ready() : Promise.all([library(), fetch(file)])).catch(() => {});
    },
    async show() {
      if (closed || state === "solid" || state === "loading") return;
      if (!can()) return turn("never");
      turn("loading");
      place.scrollIntoView({ block: "nearest" }); // the button can be in view while the figure above it is not
      try {
        await ready();
      } catch {
        if (state === "loading") turn("failed");
        return;
      }
      if (closed || state !== "loading") return; // somebody went back in the meantime
      turn("solid");
      if (!animation || still || moment !== undefined) return;
      viewer.currentTime = 0;
      viewer.play({ repetitions: 1 });
    },
    hide() {
      if (!viewer) return turn("flat");
      cancelAnimationFrame(moving);
      if (goal === undefined) viewer.pause();
      else stand(goal);
      turn("flat");
      if (!view) return;
      const again = viewer.getAttribute("camera-orbit"); // next time it starts from the picture again
      viewer.cameraOrbit = `${again} `;
      viewer.cameraOrbit = again;
      viewer.fieldOfView = viewer.getAttribute("field-of-view");
    },
    /** Goes from one moment of the animation to another, backwards too. If it is already between them, it goes on from there. */
    move(from, to) {
      cancelAnimationFrame(moving);
      goal = to;
      if (still || state !== "solid") return stand(to);
      if (at <= Math.min(from, to) || at >= Math.max(from, to)) stand(from);
      const way = Math.sign(to - from);
      let last = performance.now();
      const step = (now) => {
        const next = at + (way * Math.max(0, now - last)) / 1000;
        last = now;
        if ((to - next) * way <= 0) return stand(to);
        stand(next);
        moving = requestAnimationFrame(step);
      };
      moving = requestAnimationFrame(step);
    },
    /** What there is to see now, for those who can't see it. */
    describe(words) {
      alt = words;
      viewer?.setAttribute("alt", words);
    },
    close() {
      closed = true;
      cancelAnimationFrame(moving);
      viewer?.remove();
      viewer = null;
    },
  };
}

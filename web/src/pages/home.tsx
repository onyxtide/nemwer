/** The home page: explain Nemwer by letting people try it — lower the sun, shut the box, check a source, polish the cat. */
import { useRef, useState } from 'preact/hooks';
import type { Get } from '../app/data';
import { isLight } from '../app/frame';
import { shelf } from '../app/router';
import { IN_APP, REPOSITORY, SUPPORT_IS_OPEN } from '../app/site';
import { ready } from '../app/store';
import type { Model, Subject } from '../lib/content';
import { to } from '../lib/routes';
import { count, soFar } from '../lib/text';
import { Animal } from '../parts/animal';
import { bull } from '../parts/figures';
import { Icon } from '../parts/icon';
import { Sign } from '../parts/sign';
import { Box } from '../player/box';

interface Data {
  cat: Subject['units'][number]['animal'] | null;
  box: Model | null;
}

export const frame = 'site';

export async function load({ get }: { get: Get }): Promise<Data> {
  const [qm, box] = await Promise.all([get<Subject>('subjects/quantum-mechanics').catch(() => null), get<Model | null>('box').catch(() => null)]);
  return { cat: qm?.units[0]?.animal ?? null, box };
}

export const head = () => ({
  title: 'Nemwer: real knowledge, free for everyone',
  about: 'Short, playful lessons in which every fact shows where it comes from. The first ones are ready. We are building courses from mathematics to robotics and medicine, each from the first steps to graduate level.',
});

// Kasten and Young (1989) air mass formula and Rayleigh scattering colours (design/source/screens/p_web.py)
const airMass = (h: number) => {
  const z = 90 - h;
  return 1 / (Math.cos((z * Math.PI) / 180) + 0.50572 * Math.pow(96.07995 - z, -1.6364));
};
const through = (h: number) => [0.64, 0.55, 0.46].map((l) => Math.exp(-0.008735 * Math.pow(l, -4.08) * airMass(h)));
const mix = (a: number[], b: number[], k: number) => a.map((x, i) => Math.round(x + (b[i]! - x) * k));
const three = (a: number[], b: number[], c: number[], k: number) => (k < 0.4 ? mix(a, b, k / 0.4) : mix(b, c, (k - 0.4) / 0.6));
const rgb = (c: number[]) => `rgb(${c.join(',')})`;

function paintSky(h: number, light: boolean) {
  const t = through(h);
  const top = Math.max(...t);
  const lightCol = t.map((x) => 255 * Math.pow(x / top, 0.45));
  const low = Math.pow(Math.max(0, 1 - h / 27), 1.4);
  if (light) {
    const day = [227, 238, 250];
    const gold = [233, 176, 62];
    const ring = (d: number, dusk: number) => rgb(three(mix(day, [255, 255, 255], d), [255, 246, 232], mix([253, 226, 205], lightCol, dusk), low));
    return { sun: rgb(mix(gold, lightCol, 0.1 + low * 0.8)), sky: rgb(three(day, [246, 240, 240], [252, 226, 206], low)), r1: ring(0.8, 0.62), r2: ring(0.55, 0.4), r3: ring(0.35, 0.22), r4: ring(0.18, 0.09) };
  }
  const night = [20, 38, 74];
  const gold = [233, 176, 76];
  const ring = (blue: number, dusk: number) => rgb(mix(mix(night, [79, 154, 232], blue), mix([38, 34, 70], lightCol, dusk), low));
  return { sun: rgb(mix(gold, lightCol, 0.1 + low * 0.8)), sky: rgb(mix(night, [36, 34, 68], low)), r1: ring(0.34, 0.42), r2: ring(0.22, 0.26), r3: ring(0.12, 0.14), r4: ring(0.05, 0.05) };
}

const SKY_ASK: [text: string, say: string, right: boolean][] = [
  ['Air scattered it in other directions', 'Blue light is scattered the most. On its long way through the air it goes off in every direction, and the reds and yellows come straight to you.', true],
  ['The sun stopped making it', 'The sun shines the same all day. What changes is the way through the air. It gets much longer.', false],
  ['The ground soaked it up', 'This light has not touched the ground yet. Think about what it crosses on the way to your eyes.', false],
];

const WORKS: {
  title: string;
  authors: string;
  says: string;
  licence: string;
  url: string;
  pmcUrl?: string;
}[] = [
  {
    title: 'Probing quantum mechanics with nanoparticle matter-wave interferometry',
    authors: 'Sebastian Pedalino and five colleagues. Nature, 2026.',
    says: 'They saw interference with sodium particles of more than 7,000 atoms, and no sign that quantum theory breaks down with size.',
    licence: 'CC BY 4.0',
    url: 'https://doi.org/10.1038/s41586-025-09917-9',
    pmcUrl: 'https://pmc.ncbi.nlm.nih.gov/articles/PMC12823444/',
  },
  {
    title: 'What does it take to solve the measurement problem?',
    authors: 'Jonte R. Hance and Sabine Hossenfelder. Journal of Physics Communications, 2022.',
    says: 'They argue that the problem is real and still needs a solution. Decoherence alone does not solve it.',
    licence: 'CC BY 4.0',
    url: 'https://doi.org/10.1088/2399-6528/ac96cf',
  },
];

const STAGE_NOTES = [
  'Learn the first idea and the paws begin to shine.',
  'One part is polished. Seven to go.',
  'Two parts are polished.',
  'Three parts are polished.',
  'Half of the cat is polished.',
  'Five parts are polished.',
  'Six parts are polished.',
  'Only the ears and the eyes are left.',
  'Its eyes light up. The cat is complete.',
];

const DEPTH = [
  { name: 'Foundations', text: 'A coin that is still spinning is neither heads nor tails. An atom that nobody has checked is a bit like that.' },
  { name: 'Core', text: 'Each possible state has a number, its amplitude. Square it, and you have the chance of finding that state.' },
  { name: 'Advanced', text: 'A density matrix tells a true superposition from a state that is only unknown.' },
  { name: 'Expert', text: 'For a grain of dust in ordinary air, a superposition is gone after about 10⁻³¹ seconds. The best vacuum stretches that to 10⁻¹⁴.' },
];

export default function Home({ data: { cat, box } }: { data: Data }) {
  const [sunH, setSunH] = useState(24);
  const [asked, setAsked] = useState(false);
  const [pick, setPick] = useState<number | null>(null);
  const [srcIndex, setSrcIndex] = useState(0);
  const [ideas, setIdeas] = useState(3);
  const drag = useRef<{ y: number; h: number } | null>(null);

  const light = ready.value && isLight();
  const colours = paintSky(sunH, light);
  const low = sunH <= 0.5 || asked;
  const chosen = pick === null ? null : SKY_ASK[pick]!;
  const won = Boolean(chosen?.[2]);
  const startHref = shelf.value?.start ? to.lesson(shelf.value.start.lesson.id) : '/subjects';
  const subjects = shelf.value?.subjects ?? [];
  const lessons = subjects.reduce((sum, one) => sum + one.ready, 0);
  const work = WORKS[srcIndex]!;

  const moveSun = (next: number) => {
    const clamped = Math.max(0, Math.min(30, next));
    setSunH(clamped);
    if (clamped <= 0.5) setAsked(true);
  };

  const sunShift = Math.pow(Math.max(0, 1 - sunH / 24), 1.3).toFixed(3);
  const stageSay = ideas === 0 ? 'Raw stone' : ideas === 8 ? 'All 8 ideas' : `${ideas} of 8 ideas`;

  return (
    <>
      <div class="sky first home-hero" style={{ background: colours.sky }}>
        <div class="wrap home-hero-grid">
          <div class="home-intro">
            <h1 class="home-title">Real knowledge, free for everyone</h1>
            <p class="lead">
              Short, playful lessons in which every fact shows where it comes from. The first {lessons} are ready. We are building {subjects.length} subjects, from the first steps to graduate level.
            </p>
            <div class="home-cta">
              <a class="button wide" href={startHref}>
                Start learning
              </a>
              <a class="button ground" href="/subjects">
                See the subjects
              </a>
            </div>

            <section class="home-try" aria-label="Try a small lesson">
              {!low ? (
                <>
                  <label class="home-try-label" for="home-sun">
                    Try it: lower the sun
                    <input
                      id="home-sun"
                      type="range"
                      min="0"
                      max="30"
                      step="0.5"
                      value={30 - sunH}
                      aria-valuetext={`${airMass(sunH).toFixed(sunH < 8 ? 0 : 1)} times as much air`}
                      onInput={(event) => moveSun(30 - Number(event.currentTarget.value))}
                    />
                  </label>
                  <p aria-live="polite">Its light now crosses {airMass(sunH).toFixed(sunH < 8 ? 0 : 1)} times as much air as from straight above.</p>
                </>
              ) : (
                <>
                  <h2 class="home-try-heading">At the horizon, sunlight crosses about 38 times as much air. Where did the blue go?</h2>
                  {!won && (
                    <div class="home-opts">
                      {SKY_ASK.map(([text], idx) => (
                        <button key={text} type="button" class={`home-opt ${pick === idx ? 'is-wrong' : ''}`} onClick={() => setPick(idx)}>
                          <span class="home-opt-dot" aria-hidden="true" />
                          {text}
                        </button>
                      ))}
                    </div>
                  )}
                  {chosen && (
                    <p class="home-verdict" role="status">
                      <strong>{won ? 'Right.' : 'Not quite.'}</strong> {chosen[1]}
                    </p>
                  )}
                  {won && (
                    <p class="home-won">
                      That was a lesson. <a class="link" href="/subjects">Find another one</a>
                    </p>
                  )}
                </>
              )}
              <p class="small soft home-try-sources">
                Sources:{' '}
                <a href="https://spaceplace.nasa.gov/blue-sky/en/" target="_blank" rel="noopener">
                  NASA Space Place
                </a>{' '}
                and{' '}
                <a href="https://doi.org/10.1364/AO.28.004735" target="_blank" rel="noopener">
                  Kasten and Young, 1989
                </a>
              </p>
            </section>
          </div>

          <div class="home-scene">
            <div class="home-sun-orbit" aria-hidden="true" style={{ left: `calc(50% - ${sunShift} * min(220px, 30vw))`, '--sun-h': sunH }}>
              <span class="home-ring r4" style={{ background: colours.r4 }} />
              <span class="home-ring r3" style={{ background: colours.r3 }} />
              <span class="home-ring r2" style={{ background: colours.r2 }} />
              <span class="home-ring r1" style={{ background: colours.r1 }} />
              <span
                class="home-sun-disc"
                style={{ background: colours.sun }}
                onPointerDown={(event) => {
                  drag.current = { y: event.clientY, h: sunH };
                  event.currentTarget.setPointerCapture?.(event.pointerId);
                }}
                onPointerMove={(event) => {
                  if (drag.current) {
                    const scale = window.innerWidth <= 759 ? 7.2 : 13.2;
                    moveSun(drag.current.h - (event.clientY - drag.current.y) / scale);
                  }
                }}
                onPointerUp={() => (drag.current = null)}
                onPointerCancel={() => (drag.current = null)}
              />
            </div>
            <img class="home-bull" src={bull} alt="The Nemwer bull standing on the horizon, with the sun behind its horns" width="640" height="860" />
          </div>
        </div>
        <div class="horizon" />
      </div>

      <section class="wrap home-section">
        <h2 class="home-h2">What do you want to know?</h2>
        <p class="lead soft">Pick one, or follow an idea from one subject into the next.</p>
        <ul class="home-subjects">
          {subjects.map((one) => (
            <li key={one.id}>
              <a class={`home-subject ${one.ready ? '' : 'later'}`} href={to.map(one.id)}>
                <Sign subject={one.id} size={58} />
                <span>{one.title}</span>
                {one.ready > 0 && <small class="soft">{count(one.ready, 'lesson')}</small>}
              </a>
            </li>
          ))}
        </ul>
        <p class="soft subjects-note">{soFar(subjects)}</p>
      </section>

      <section id="lesson" class="wrap home-section home-split">
        <div class="home-box-card">
          <div class="home-box-stage">
            <Box model={box ?? undefined} early={false} />
          </div>
        </div>
        <div class="home-split-words">
          <h2 class="home-h2">It starts with something you can picture</h2>
          <p class="lead">A cat in a box. A coin on the kitchen table. Then you turn it, sort it, predict it and work it out yourself.</p>
          <p class="lead">A wrong answer costs nothing. It tells you what went wrong, and you try again.</p>
          <p class="home-split-btn">
            <a class="button quiet" href={startHref}>
              Play this lesson
            </a>
          </p>
        </div>
      </section>

      <section id="sources" class="home-band">
        <div class="wrap home-section home-split">
          <div class="home-split-words">
            <h2 class="home-h2">Every fact shows where it comes from</h2>
            <p class="lead">Tap a number in any lesson. You see the work behind it, the exact place, and what we took from it.</p>
            <p class="lead">Lessons are free to copy, change and share under CC BY-SA 4.0. The code is source-available under MITNC-1.1.</p>
            <p class="home-links">
              <a class="link" href="/sources">
                See all sources
              </a>
              {!IN_APP && (
                <a class="link" href={REPOSITORY} target="_blank" rel="noopener">
                  Nemwer on GitHub <Icon name="open-outside" size={20} />
                </a>
              )}
            </p>
          </div>
          <div class="home-cite-demo">
            <p class="home-cite-quote">
              Quantum theory has passed every test so{' '}
              <span class="nowrap">
                far.
                <button type="button" class="home-cite-num" aria-label="Source 1" aria-pressed={srcIndex === 0} onClick={() => setSrcIndex(0)}>
                  1
                </button>
              </span>{' '}
              Why a measurement ends with one single result is still an open{' '}
              <span class="nowrap">
                question.
                <button type="button" class="home-cite-num" aria-label="Source 2" aria-pressed={srcIndex === 1} onClick={() => setSrcIndex(1)}>
                  2
                </button>
              </span>
            </p>
            <div class="home-cite-card" aria-live="polite">
              <h3>{work.title}</h3>
              <p class="small soft">{work.authors}</p>
              <p class="home-cite-says">{work.says}</p>
              <p class="small home-cite-foot">
                <a class="link" href={work.url} target="_blank" rel="noopener">
                  Open the original <Icon name="open-outside" size={18} />
                </a>
                {work.pmcUrl && (
                  <a class="link" href={work.pmcUrl} target="_blank" rel="noopener">
                    Read on PubMed Central <Icon name="open-outside" size={18} />
                  </a>
                )}
                <span class="soft">{work.licence}</span>
              </p>
            </div>
          </div>
        </div>
      </section>

      {cat && (
        <section class="wrap home-section home-split">
          <div class="home-split-words">
            <h2 class="home-h2">Learn, and the stone begins to shine</h2>
            <p class="lead">Every chapter has an animal of raw stone, each with a true story. Every idea you learn polishes a part, until a figurine of blue glass and gold stands in your profile.</p>
            <div class="home-stages-control">
              <label class="home-try-label" for="home-ideas">
                Try it: learn eight ideas
                <div class="home-stage-suns" aria-hidden="true">
                  {Array.from({ length: 8 }, (_, idx) => (
                    <svg key={idx} width="32" height="32" viewBox="0 0 32 32">
                      <circle cx="16" cy="16" r="9" fill="none" stroke="var(--nw-edge)" stroke-width="2.6" />
                      <circle cx="16" cy="16" r="10.3" fill="var(--nw-gold)" style={{ opacity: idx < ideas ? '1' : '0' }} />
                    </svg>
                  ))}
                </div>
                <input
                  id="home-ideas"
                  type="range"
                  min="0"
                  max="8"
                  step="1"
                  value={ideas}
                  aria-valuetext={stageSay}
                  onInput={(event) => setIdeas(Number(event.currentTarget.value))}
                />
              </label>
              <p aria-live="polite" class="home-stage-note">
                <strong>{stageSay}.</strong> {STAGE_NOTES[ideas]}
              </p>
            </div>
          </div>
          <div class="home-cat-stage">
            <div class="home-cat-shadow" aria-hidden="true" />
            <Animal animal={cat} now={{ known: ideas, total: 8, whole: ideas === 8 }} class="home-cat-figure" />
          </div>
        </section>
      )}

      <section class="home-depth">
        <div class="wrap home-depth-head">
          <h2 class="home-h2">One idea, as deep as you like</h2>
          <p class="lead soft">Everyone starts on the surface. Go down when you are ready, and stop where you like.</p>
        </div>
        {DEPTH.map(({ name, text }, idx) => (
          <div key={name} class={`home-stratum stratum-${idx}`}>
            <div class="home-stratum-arch">
              <div class="wrap home-stratum-row">
                <h3>{name}</h3>
                <p>{text}</p>
              </div>
            </div>
          </div>
        ))}
        <div class="home-closing">
          <div class="wrap home-closing-row">
            <div>
              <h2 class="home-h2">Free for everyone, with no ads</h2>
              <p class="lead">Nothing is locked and nobody pays for more. Nemwer explains how things work. It does not give medical, legal or financial advice.</p>
            </div>
            {SUPPORT_IS_OPEN ? (
              <a class="button" href="/support">
                Support Nemwer
              </a>
            ) : (
              <a class="button" href={startHref}>
                Start learning
              </a>
            )}
          </div>
        </div>
      </section>
    </>
  );
}

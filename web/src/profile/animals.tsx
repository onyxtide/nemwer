/** Your animals: finished figurines that you can turn round, stones in progress, and raw stones waiting in other chapters. */
import { useEffect, useState } from 'preact/hooks';
import { source } from '../app/data';
import { shelf } from '../app/router';
import { clock, state } from '../app/store';
import type { ChapterMap, Subject, Unit } from '../lib/content';
import { chapter } from '../lib/learn';
import { to } from '../lib/routes';
import { count } from '../lib/text';
import { byline, published } from '../lib/works';
import { Animal, looksLike } from '../parts/animal';
import { Icon } from '../parts/icon';
import { Sheet } from '../parts/sheet';
import { Sign } from '../parts/sign';
import { Turnable } from '../player/solid';

interface Entry {
  subject: Subject;
  unit: Unit;
  now: ReturnType<typeof chapter>;
}

function FigureSheet({ entry, onClose }: { entry: Entry; onClose(): void }) {
  const [details, setDetails] = useState<ChapterMap | null>(null);
  useEffect(() => {
    let alive = true;
    source.get<ChapterMap>(`chapters/${entry.subject.id}/${entry.unit.id}`).then((data) => alive && setDetails(data), () => {});
    return () => {
      alive = false;
    };
  }, [entry.subject.id, entry.unit.id]);

  const animal = details?.animal ?? entry.unit.animal;
  const link = details?.animal.link ?? details?.animal.source.link;
  const { figure } = animal;
  const picture = <Animal animal={animal} now={entry.now} class="story-animal" />;

  return (
    <Sheet title={animal.name} onClose={onClose}>
      {figure && entry.now.whole ? (
        <div class="figure-turn">
          <Turnable model={{ type: 'model', model: animal.model, file: `${figure.folder}/model.glb`, alt: looksLike(animal, entry.now), ...(figure.view ? { view: figure.view } : {}) }} picture={picture} />
        </div>
      ) : (
        picture
      )}
      <p class="small soft figure-status">
        {entry.now.whole ? `Complete, ${entry.now.known} of ${count(entry.now.total, 'idea')}` : `${entry.now.known} of ${count(entry.now.total, 'idea')}`}
      </p>
      {details && (
        <>
          <p class="figure-story">{details.animal.story}</p>
          <p class="small soft story-source">
            {[details.animal.source.title, byline(details.animal.source), published(details.animal.source), details.animal.where].filter(Boolean).join('. ')}
          </p>
          {link && (
            <a class="link" href={link} target="_blank" rel="noopener">
              Read it there <Icon name="open-outside" size={20} />
            </a>
          )}
        </>
      )}
      <p class="figure-go">
        <a class="button quiet" href={to.map(entry.subject.id, entry.unit.id)} onClick={onClose}>
          Open the chapter
        </a>
      </p>
    </Sheet>
  );
}

export function AnimalsView({ begun }: { begun: Subject[] }) {
  const [allSubjects, setAllSubjects] = useState<Record<string, Subject>>({});
  const [picked, setPicked] = useState<Entry | null>(null);

  // Also load any subjects on the shelf that already have maps, so learners see animals waiting in raw stone.
  useEffect(() => {
    let alive = true;
    const withMaps = (shelf.value?.subjects ?? []).filter((one) => one.units > 0).map((one) => one.id);
    for (const id of withMaps) {
      if (allSubjects[id]) continue;
      source.get<Subject>(`subjects/${id}`).then((one) => alive && setAllSubjects((prev) => ({ ...prev, [id]: one })), () => {});
    }
    return () => {
      alive = false;
    };
  }, [shelf.value]);

  const byId = new Map<string, Subject>();
  for (const one of begun) byId.set(one.id, one);
  for (const one of Object.values(allSubjects)) if (!byId.has(one.id)) byId.set(one.id, one);

  const entries: Entry[] = [...byId.values()].flatMap((subject) =>
    subject.units.map((unit) => ({ subject, unit, now: chapter(state.value, unit, clock.value) })),
  );
  const active = entries
    .filter(({ now }) => now.begun)
    .sort((a, b) => Number(b.now.whole) - Number(a.now.whole) || b.now.known / (b.now.total || 1) - a.now.known / (a.now.total || 1));
  const waiting = entries.filter(({ now }) => !now.begun);

  return (
    <>
      <div class="sky first animals-sky">
        <div class="wrap above animals-top">
          <div class="animals-words">
            <a class="link way-back" href="/profile">
              <Icon name="back" />
              Your profile
            </a>
            <h1 class="page-title">Your animals</h1>
            <p class="lead soft">Every chapter has one, of raw stone. Each idea you learn polishes a part, until a figurine of blue glass and gold stands here.</p>
          </div>
          {active.length > 0 && (
            <div class="animals-stage wait">
              {active.map((entry) => {
                const { unit, now } = entry;
                const subtitle = now.whole ? 'Complete' : `${now.known} of ${count(now.total, 'idea')}`;
                return (
                  <button
                    key={`${entry.subject.id}/${unit.id}`}
                    type="button"
                    class={`animal-spot ${now.whole ? 'is-whole' : ''}`}
                    onClick={() => setPicked(entry)}
                  >
                    {unit.animal.figure ? (
                      <Animal animal={unit.animal} now={now} />
                    ) : (
                      <span class="animal-placeholder">
                        <Sign subject={entry.subject.id} size={56} />
                      </span>
                    )}
                    <strong>{unit.animal.name}</strong>
                    <span class="small soft">{subtitle}</span>
                  </button>
                );
              })}
            </div>
          )}
        </div>
        <div class="horizon" />
      </div>

      <div class="wrap section">
        <h2 class="title">Still raw stone</h2>
        {waiting.length > 0 ? (
          <>
            <ul class="grid">
              {waiting.slice(0, 24).map((entry) => (
                <li key={`${entry.subject.id}/${entry.unit.id}`} class="line">
                  <a class="chapter-row" href={to.map(entry.subject.id, entry.unit.id)}>
                    <Sign subject={entry.subject.id} size={46} begun={false} />
                    <span>
                      <strong>{entry.unit.animal.name}</strong>
                      <span class="small soft">
                        {entry.subject.title}, “{entry.unit.title}”
                      </span>
                    </span>
                  </a>
                </li>
              ))}
            </ul>
            <p class="small soft animals-note">Each one has a true story in the history of its subject.</p>
          </>
        ) : (
          <p class="small soft profile-empty">Every chapter here has already begun. More chapters are on the way.</p>
        )}
      </div>

      {picked && <FigureSheet entry={picked} onClose={() => setPicked(null)} />}
    </>
  );
}

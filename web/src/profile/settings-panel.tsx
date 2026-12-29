/** Settings for goal, look, lesson text size, reading aloud, less movement, and local data. */
import { useEffect, useRef, useState } from 'preact/hooks';
import { change, clock, keeps, settings, state, store } from '../app/store';
import { dayOf } from '../lib/day';
import { numbers, setting } from '../lib/learn';
import { SIZES, type Settings } from '../lib/state';
import { capital, count, small } from '../lib/text';
import { Icon } from '../parts/icon';

const LOOKS: { value: Settings['look']; label: string }[] = [
  { value: 'dark', label: 'Dark' },
  { value: 'light', label: 'Light' },
  { value: 'device', label: 'Like my device' },
];

function ConfirmDelete({ onConfirm, onClose }: { onConfirm(): void; onClose(): void }) {
  const box = useRef<HTMLDialogElement>(null);
  useEffect(() => {
    const dialog = box.current!;
    dialog.showModal();
    return () => dialog.close();
  }, []);
  return (
    <dialog ref={box} class="sheet" aria-labelledby="delete-title" onClose={onClose} onClick={(event) => event.target === event.currentTarget && box.current?.close()}>
      <div class="sheet-body">
        <div class="sheet-top">
          <h1 id="delete-title" class="title">
            Delete everything stored here?
          </h1>
          <button type="button" class="round" aria-label="Close" onClick={() => box.current?.close()}>
            <Icon name="close" />
          </button>
        </div>
        <p class="set-confirm-text">This clears your progress, reviews, saved items, and settings in this browser. Download a copy first if you might want them back.</p>
        <div class="set-confirm-actions">
          <button type="button" class="button" autoFocus onClick={() => box.current?.close()}>
            Keep my data
          </button>
          <button
            type="button"
            class="button quiet set-danger"
            onClick={() => {
              onConfirm();
              box.current?.close();
            }}
          >
            Yes, delete it all
          </button>
        </div>
      </div>
    </dialog>
  );
}

export function SettingsPanel({ heading = true }: { heading?: boolean }) {
  const now = settings.value;
  const [notice, setNotice] = useState('');
  const [confirming, setConfirming] = useState(false);
  const picker = useRef<HTMLInputElement>(null);

  const update = (patch: Partial<Settings>) => change((all) => setting(all, patch));

  const download = () => {
    const blob = new Blob([store.text()], { type: 'application/json' });
    const url = URL.createObjectURL(blob);
    const day = dayOf(clock.peek() || Date.now());
    const link = Object.assign(document.createElement('a'), { href: url, download: `nemwer-${day}.json` });
    document.body.append(link);
    link.click();
    link.remove();
    setTimeout(() => URL.revokeObjectURL(url), 1000);
    setNotice(`Downloaded nemwer-${day}.json.`);
  };

  const restore = async (file: File | undefined) => {
    if (!file) return;
    try {
      const text = await file.text();
      if (store.bring(text)) setNotice('Your saved progress has been restored.');
      else setNotice('That file does not look like Nemwer data.');
    } catch {
      setNotice('Could not read that file.');
    }
  };

  const erase = () => {
    store.forget();
    setNotice('Everything stored in this browser has been deleted.');
  };

  return (
    <section class="profile-section">
      {heading && <h2 class="title">Settings</h2>}
      <div class="set-grid">
        <div class="set-col">
          <div class="set-row">
            <span class="set-words">
              <strong>
                {capital(small(now.goal))} {now.goal === 1 ? 'idea' : 'ideas'} a day
              </strong>
              <span class="small soft">About {now.goal * 8} minutes</span>
            </span>
            <button type="button" class="round set-step" aria-label="Fewer ideas" disabled={now.goal <= 1} onClick={() => update({ goal: Math.max(1, now.goal - 1) })}>
              −
            </button>
            <button type="button" class="round set-step" aria-label="More ideas" disabled={now.goal >= 5} onClick={() => update({ goal: Math.min(5, now.goal + 1) })}>
              +
            </button>
          </div>
          <label class="set-name-field" for="set-name">
            <span class="set-label">Your name</span>
            <span class="small soft">Optional. Stays in this browser only.</span>
            <input
              id="set-name"
              type="text"
              maxLength={60}
              value={now.name}
              placeholder="Your profile"
              autocomplete="given-name"
              onInput={(event) => update({ name: event.currentTarget.value })}
            />
          </label>
        </div>

        <div class="set-col">
          <div class="set-look" role="group" aria-label="Look">
            {LOOKS.map(({ value, label }) => (
              <button key={value} type="button" aria-pressed={now.look === value} onClick={() => update({ look: value })}>
                {label}
              </button>
            ))}
          </div>

          <div class="set-size">
            <label for="set-size" class="set-size-row">
              <span class="set-label">Text</span>
              <span class="set-a-small" aria-hidden="true">
                A
              </span>
              <input
                id="set-size"
                type="range"
                min={SIZES.least}
                max={SIZES.most}
                step="1"
                value={now.size}
                aria-label="Text size in lessons"
                aria-valuetext={`${now.size} pixels`}
                onInput={(event) => update({ size: Number(event.currentTarget.value) })}
              />
              <span class="set-a-big" aria-hidden="true">
                A
              </span>
            </label>
            <p class="soft set-preview" style={{ fontSize: `${now.size}px` }}>
              Lessons will look this big.
            </p>
          </div>

          <label class="switch-row" for="set-aloud">
            <span class="switch-words">
              <strong>Read lessons aloud</strong>
              <span class="small soft">Every picture is described too</span>
            </span>
            <input
              id="set-aloud"
              type="checkbox"
              role="switch"
              class="nw-switch"
              {...({ switch: '' } as Record<string, string>)}
              checked={now.aloud}
              onChange={(event) => update({ aloud: event.currentTarget.checked })}
            />
          </label>

          <label class="switch-row" for="set-still">
            <span class="switch-words">
              <strong>Less movement</strong>
              <span class="small soft">Suns and animals keep still</span>
            </span>
            <input
              id="set-still"
              type="checkbox"
              role="switch"
              class="nw-switch"
              {...({ switch: '' } as Record<string, string>)}
              checked={now.still}
              onChange={(event) => update({ still: event.currentTarget.checked })}
            />
          </label>
        </div>

        <div class="set-col">
          <div class="set-row">
            <span class="set-words">
              <strong>No account needed</strong>
              <span class="small soft">{keeps.value ? 'Everything is kept in this browser' : 'This browser does not let Nemwer save your progress'}</span>
            </span>
          </div>
          <p class="small soft set-summary">
            {count(numbers(state.value).ideas, 'learned idea')} and {count(state.value.kept.length, 'saved item')} stored here.
          </p>
          <div class="set-data-actions">
            <button type="button" class="link" onClick={download}>
              Download my data
            </button>
            <button type="button" class="link" onClick={() => picker.current?.click()}>
              Restore from a file
            </button>
            <button type="button" class="link set-danger-link" onClick={() => setConfirming(true)}>
              Delete it all
            </button>
            <input
              ref={picker}
              type="file"
              accept="application/json,.json"
              class="hidden"
              tabIndex={-1}
              aria-hidden="true"
              onChange={(event) => {
                void restore(event.currentTarget.files?.[0]);
                event.currentTarget.value = '';
              }}
            />
          </div>
          <p class="small soft set-notice" role="status">
            {notice}
          </p>
        </div>
      </div>
      {confirming && <ConfirmDelete onConfirm={erase} onClose={() => setConfirming(false)} />}
    </section>
  );
}

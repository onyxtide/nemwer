/** Holds the state while the page is open, and writes every change to the device. */
import { signal, type Signal } from '@preact/signals';
import { emptyState, readState, writeState, type State } from './state';

/** Where the text is kept. The apps can put something else here than the storage of a browser. */
export interface Shelf {
  read(): string | null;
  write(text: string): void;
  clear(): void;
}

export interface Store {
  state: Signal<State>;
  /** False until the kept state was loaded. The first drawing of a page must not depend on it. */
  ready: Signal<boolean>;
  /** False when this browser doesn't let us keep anything. */
  keeps: Signal<boolean>;
  load(): void;
  act(change: (state: State) => State): void;
  bring(text: string): boolean;
  text(): string;
  forget(): void;
}

export function createStore(shelf: Shelf): Store {
  const state = signal(emptyState());
  const ready = signal(false);
  const keeps = signal(true);
  let foreign = false; // something is there that we can't read, so we don't write over it

  const save = () => {
    if (foreign) return;
    try {
      shelf.write(writeState(state.value));
      keeps.value = true;
    } catch {
      keeps.value = false;
    }
  };

  return {
    state,
    ready,
    keeps,
    load() {
      try {
        const text = shelf.read();
        const known = text === null ? null : readState(text);
        foreign = text !== null && known === null;
        if (known) state.value = known;
        keeps.value = !foreign;
      } catch {
        keeps.value = false;
      }
      ready.value = true;
    },
    act(change) {
      const next = change(state.value);
      if (next === state.value) return;
      state.value = next;
      save();
    },
    bring(text) {
      const known = readState(text);
      if (!known) return false;
      foreign = false;
      state.value = known;
      save();
      return true;
    },
    text: () => writeState(state.value),
    forget() {
      state.value = emptyState();
      foreign = false;
      try {
        shelf.clear();
        keeps.value = true;
      } catch {
        keeps.value = false;
      }
    },
  };
}

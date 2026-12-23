/** The one state of the page, kept in this browser. */
import { computed, signal } from '@preact/signals';
import { createStore, type Shelf } from '../lib/store';

const NAME = 'nemwer';

const browser: Shelf = {
  read: () => localStorage.getItem(NAME),
  write: (text) => localStorage.setItem(NAME, text),
  clear: () => localStorage.removeItem(NAME),
};

export const store = createStore(browser);
export const { state, ready, keeps, act } = store;

/** Now, as far as the pages know. It stands still while somebody reads, and moves on when something happens. */
export const clock = signal(0);
export const settings = computed(() => state.value.settings);
export const begun = computed(() => Object.keys(state.value.lessons).length > 0);

/** Changes the state and moves the clock on. */
export function change(work: Parameters<typeof act>[0]): void {
  clock.value = Date.now();
  act(work);
}

export function startStore(): void {
  clock.value = Date.now();
  store.load();
  // another tab of Nemwer has learned something
  addEventListener('storage', (event) => {
    if (event.key === NAME || event.key === null) store.load();
  });
  // somebody comes back to a page that was open since yesterday
  document.addEventListener('visibilitychange', () => {
    if (!document.hidden) clock.value = Date.now();
  });
}

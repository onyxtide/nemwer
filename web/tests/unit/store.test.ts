import { describe, expect, it } from 'vitest';
import { emptyState, readState, writeState } from '../../src/lib/state';
import { createStore, type Shelf } from '../../src/lib/store';
import * as learn from '../../src/lib/learn';

const now = new Date('2026-12-23T18:30:00').getTime();
const learned = (id: string, state = emptyState()) => learn.finish(state, { id, teaches: [id], cards: [] }, now);
const memory = (first: string | null = null) => {
  let kept = first;
  const shelf: Shelf & { kept(): string | null } = { read: () => kept, write: (text) => void (kept = text), clear: () => void (kept = null), kept: () => kept };
  return shelf;
};

describe('the kept state', () => {
  it('comes back as it was', () => {
    const state = learn.finish(learn.begin(emptyState(), 'a/b', now), { id: 'a/b', teaches: ['a/x'], cards: [{ id: 'q', concept: 'a/x' }] }, now);
    expect(readState(writeState(state))).toEqual(state);
  });

  it('refuses what is not ours', () => {
    expect(readState('')).toBeNull();
    expect(readState('no json')).toBeNull();
    expect(readState('[]')).toBeNull();
    expect(readState('{"hello":"world"}')).toBeNull();
    expect(readState(JSON.stringify({ app: 'nemwer', version: 99, state: {} }))).toBeNull();
  });

  it('fills in what an older version did not know, and drops what makes no sense', () => {
    const state = readState(
      JSON.stringify({
        app: 'nemwer',
        version: 1,
        state: {
          settings: { goal: 40, look: 'purple', size: 'big', name: 7 },
          concepts: { 'a/x': now, 'a/broken': 'yes', '<script>': now },
          cards: { 'a/b#q': { due: now, concept: 'a/x' }, 'a/b#bad': { due: 'tomorrow', concept: 'a/x' } },
          days: { '2026-12-23': { ideas: 2 }, someday: { ideas: 1 } },
          kept: [{ id: 'word:a/b:t', kind: 'word', lesson: 'a/b', words: 'Term', at: now }, { kind: 'virus' }, null],
        },
      }),
    )!;
    expect(state.settings).toEqual({ ...emptyState().settings, goal: 5 });
    expect(Object.keys(state.concepts)).toEqual(['a/x']);
    expect(Object.keys(state.cards)).toEqual(['a/b#q']);
    expect(state.days).toEqual({ '2026-12-23': { ideas: 2, reviews: 0, right: 0, seconds: 0 } });
    expect(state.kept).toHaveLength(1);
    expect(state.lessons).toEqual({});
  });
});

describe('the store', () => {
  it('starts empty, loads what is there and writes every change', () => {
    const shelf = memory(writeState(learned('a/x')));
    const store = createStore(shelf);
    expect(store.state.value.lessons).toEqual({});
    expect(store.ready.value).toBe(false);
    store.load();
    expect(store.ready.value).toBe(true);
    expect(Object.keys(store.state.value.lessons)).toEqual(['a/x']);
    store.act((state) => learned('a/y', state));
    expect(Object.keys(readState(shelf.kept()!)!.lessons)).toEqual(['a/x', 'a/y']);
  });

  it('goes on without storage, and says that nothing is kept', () => {
    const broken: Shelf = {
      read: () => { throw new Error('not allowed'); },
      write: () => { throw new Error('full'); },
      clear: () => { throw new Error('not allowed'); },
    };
    const store = createStore(broken);
    store.load();
    store.act((state) => learned('a/x', state));
    expect(Object.keys(store.state.value.lessons)).toEqual(['a/x']);
    expect(store.keeps.value).toBe(false);
  });

  it('does not overwrite data that it cannot read', () => {
    const shelf = memory(JSON.stringify({ app: 'nemwer', version: 99, state: { from: 'the future' } }));
    const store = createStore(shelf);
    store.load();
    store.act((state) => learned('a/x', state));
    expect(shelf.kept()).toContain('the future');
    expect(store.keeps.value).toBe(false);
  });

  it('takes over a file from another device, and refuses a wrong one', () => {
    const store = createStore(memory());
    store.load();
    expect(store.bring('nonsense')).toBe(false);
    expect(store.bring(writeState(learned('a/x')))).toBe(true);
    expect(Object.keys(store.state.value.lessons)).toEqual(['a/x']);
  });

  it('forgets everything when asked', () => {
    const shelf = memory(writeState(learned('a/x')));
    const store = createStore(shelf);
    store.load();
    store.forget();
    expect(store.state.value).toEqual(emptyState());
    expect(shelf.kept()).toBeNull();
  });
});

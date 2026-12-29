import { act, state } from '../app/store';
import { drop, findKept, keep, type NewKept } from '../lib/learn';
import { Bookmark } from './bar';

const NAMES = { picture: 'this picture', formula: 'this formula', word: 'this word', question: 'this question', note: 'this step', source: 'this source' };

/** A bookmark that saves one thing in the profile, or takes it out again. `onChange` hears what happened. With `words` it says so, too. */
export function Keep({ item, onChange, words = false }: { item: NewKept; onChange?: (id: string, taken: ReturnType<typeof findKept> | null) => void; words?: boolean }) {
  const old = findKept(state.value, item);
  const tap = () => {
    if (old) act((now) => drop(now, old.id));
    else act((now) => keep(now, item, Date.now()));
    onChange?.(old?.id ?? findKept(state.value, item)!.id, old ?? null);
  };
  return <Bookmark on={old !== undefined} what={NAMES[item.kind]} words={words} onClick={tap} />;
}

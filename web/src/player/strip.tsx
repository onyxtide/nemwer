/** One line under the bar that says what just happened, with a way to undo it. */
import { act, state } from '../app/store';
import type { Kept } from '../lib/state';
import { daysBetween, dayOf } from '../lib/day';
import { putBack, remember } from '../lib/learn';
import { to } from '../lib/routes';
import { Sun } from '../parts/icon';

export type News = { kind: 'left' } | { kind: 'kept'; id: string } | { kind: 'dropped'; item: Kept };

export function Strip({ news, onStart, onClose }: { news: News; onStart(): void; onClose(): void }) {
  if (news.kind === 'left') {
    return (
      <div class="strip" role="status">
        <span>You left off here</span>
        <button type="button" class="link" onClick={onStart}>
          From the start
        </button>
      </div>
    );
  }
  if (news.kind === 'dropped') {
    return (
      <div class="strip" role="status">
        <span>No longer saved</span>
        <button
          type="button"
          class="link"
          onClick={() => {
            act((now) => putBack(now, news.item));
            onClose();
          }}
        >
          Undo
        </button>
      </div>
    );
  }
  const item = state.value.kept.find((one) => one.id === news.id);
  if (!item) return null;
  const set = (on: boolean) => act((now) => remember(now, news.id, on, Date.now()));
  if (!item.memory) {
    return (
      <div class="strip" role="status">
        <span>
          Saved in <a href={to.profile('saved')}>your profile</a>
        </span>
        <button type="button" class="link" onClick={() => set(true)}>
          Remember it too
        </button>
      </div>
    );
  }
  const days = daysBetween(dayOf(Date.now()), dayOf(item.memory.due));
  return (
    <div class="strip" role="status">
      <span class="strip-sun">
        <Sun state="known" size={24} /> It comes back {days <= 0 ? 'today' : days === 1 ? 'tomorrow' : `in ${days} days`}
      </span>
      <button type="button" class="link" onClick={() => set(false)}>
        Undo
      </button>
    </div>
  );
}

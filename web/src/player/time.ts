import { useEffect } from 'preact/hooks';
import { act } from '../app/store';
import { spend } from '../lib/learn';

/** Counts the time that a page is really in front of somebody. A new `part` starts a new count, and without one nothing counts. */
export function useTime(part: string | null): void {
  useEffect(() => {
    if (part === null) return;
    let since = document.hidden ? 0 : performance.now();
    const stop = () => {
      const seconds = since ? (performance.now() - since) / 1000 : 0;
      since = 0;
      if (seconds >= 1) act((state) => spend(state, seconds, Date.now()));
    };
    const turn = () => (document.hidden ? stop() : (since ||= performance.now()));
    document.addEventListener('visibilitychange', turn);
    return () => {
      document.removeEventListener('visibilitychange', turn);
      stop();
    };
  }, [part]);
}

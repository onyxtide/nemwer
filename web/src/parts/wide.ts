import { useEffect, useLayoutEffect, useState } from 'preact/hooks';

/** Whether the window is like this. The first drawing can't know it, so it takes what the server took. */
export function useMedia(words: string, first: boolean): boolean {
  const [now, set] = useState(first);
  useEffect(() => {
    const query = matchMedia(words);
    const read = () => set(query.matches);
    read();
    query.addEventListener('change', read);
    return () => query.removeEventListener('change', read);
  }, [words]);
  return now;
}

/** True in a window of at least this width. */
export const useWide = (least = 900): boolean => useMedia(`(min-width: ${least}px)`, true);

/** The width of something on the page, and 0 until it is known. */
export function useWidth(box: { current: HTMLElement | null }): number {
  const [width, set] = useState(0);
  useLayoutEffect(() => {
    const read = () => set(box.current?.clientWidth ?? 0);
    read();
    const watch = new ResizeObserver(read);
    if (box.current) watch.observe(box.current);
    return () => watch.disconnect();
  }, []);
  return width;
}

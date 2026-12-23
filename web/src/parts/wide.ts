import { useEffect, useState } from 'preact/hooks';

/** True where a page has room for two columns. The first drawing takes the wide form, as the server does. */
export function useWide(): boolean {
  const [wide, set] = useState(true);
  useEffect(() => {
    const query = matchMedia('(min-width: 900px)');
    const read = () => set(query.matches);
    read();
    query.addEventListener('change', read);
    return () => query.removeEventListener('change', read);
  }, []);
  return wide;
}

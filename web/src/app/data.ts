/** Loads the files that scripts/content.mjs wrote, each one once. */

export type Get = <T>(name: string) => Promise<T>;

/** There is no such file, so the address is wrong. */
export class Missing extends Error {}

export interface Source {
  get: Get;
  /** Something that is here already. The first drawing of a page needs it without waiting. */
  have<T>(name: string): T | undefined;
  put(files: Record<string, unknown>): void;
}

export function createSource(read: (name: string) => Promise<unknown>): Source {
  const here = new Map<string, unknown>();
  const coming = new Map<string, Promise<unknown>>();
  return {
    get<T>(name: string): Promise<T> {
      if (here.has(name)) return Promise.resolve(here.get(name) as T);
      let wanted = coming.get(name);
      if (!wanted) {
        wanted = read(name)
          .then((value) => {
            here.set(name, value);
            return value;
          })
          .finally(() => coming.delete(name)); // so that a failure can be tried again
        coming.set(name, wanted);
      }
      return wanted as Promise<T>;
    },
    have: <T>(name: string) => here.get(name) as T | undefined,
    put(files) {
      for (const [name, value] of Object.entries(files)) here.set(name, value);
    },
  };
}

async function fetchFile(name: string): Promise<unknown> {
  const answer = await fetch(`/data/${name}.json`);
  const isJson = answer.headers.get('content-type')?.includes('json');
  if (answer.status === 404 || (answer.ok && !isJson)) throw new Missing(name);
  if (!answer.ok) throw new Error(`${name}: ${answer.status}`);
  return answer.json();
}

export const source = createSource(fetchFile);

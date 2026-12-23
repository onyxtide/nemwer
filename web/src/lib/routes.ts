/** Every address of the site. The page for each name is in app/pages.ts. */

export type RouteName =
  | 'home' | 'today' | 'subjects' | 'map' | 'lesson' | 'lesson-sources' | 'review' | 'profile'
  | 'settings' | 'sources' | 'support' | 'privacy' | 'licences' | 'lost';

export interface Route {
  name: RouteName;
  params: Record<string, string>;
}

export const PROFILE_PARTS = ['progress', 'hints', 'saved', 'animals'] as const;

const ROUTES: [RouteName, string][] = [
  ['home', '/'],
  ['today', '/today'],
  ['subjects', '/subjects'],
  ['map', '/subjects/:subject'],
  ['map', '/subjects/:subject/:unit'],
  ['lesson', '/learn/:subject/:lesson'],
  ['lesson-sources', '/learn/:subject/:lesson/sources'],
  ['review', '/review'],
  ['profile', '/profile'],
  ['profile', '/profile/:part'],
  ['settings', '/settings'],
  ['sources', '/sources'],
  ['support', '/support'],
  ['privacy', '/privacy'],
  ['licences', '/licences'],
];

const SLUG = /^[a-z0-9]+(-[a-z0-9]+)*$/;

export function match(path: string): Route {
  const given = path.split('/').filter(Boolean);
  for (const [name, pattern] of ROUTES) {
    const wanted = pattern.split('/').filter(Boolean);
    if (wanted.length !== given.length) continue;
    const params: Record<string, string> = {};
    const fits = wanted.every((part, n) => {
      if (!part.startsWith(':')) return part === given[n];
      params[part.slice(1)] = given[n]!;
      return SLUG.test(given[n]!);
    });
    if (!fits) continue;
    if (params.part && !(PROFILE_PARTS as readonly string[]).includes(params.part)) continue;
    return { name, params };
  }
  return { name: 'lost', params: {} };
}

/** `lesson` is a whole id, such as physics/light. */
export const to = {
  map: (subject: string, unit?: string) => `/subjects/${subject}${unit ? `/${unit}` : ''}`,
  lesson: (lesson: string, step?: string) => `/learn/${lesson}${step ? `#${step}` : ''}`,
  sources: (lesson: string) => `/learn/${lesson}/sources`,
  profile: (part: (typeof PROFILE_PARTS)[number]) => `/profile/${part}`,
};

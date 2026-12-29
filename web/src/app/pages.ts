import type { ComponentType } from 'preact';
import type { RouteName } from '../lib/routes';
import type { Get } from './data';

export interface Head {
  title: string;
  about: string;
  /** False for pages that belong to one person, such as their profile. */
  listed?: boolean;
  /** What search engines read about a lesson. */
  facts?: object;
}

export interface PageProps<D = unknown> {
  data: D;
  params: Record<string, string>;
}

export interface Page<D = any> {
  default: ComponentType<PageProps<D>>;
  head(data: D, params: Record<string, string>): Head;
  load?(at: { params: Record<string, string>; get: Get }): Promise<D>;
  frame?: Frame | (() => Frame);
}

/** What stands around a page: the menu and the foot, the menu alone, only its form for wide screens, or nothing as in a lesson. */
export type Frame = 'app' | 'site' | 'menu' | 'head' | 'none';

export const pages: Record<RouteName, () => Promise<Page>> = {
  home: () => import('../pages/home'),
  today: () => import('../pages/today'),
  subjects: () => import('../pages/subjects'),
  map: () => import('../pages/map'),
  lesson: () => import('../pages/lesson'),
  'lesson-sources': () => import('../pages/lesson-sources'),
  review: () => import('../pages/review'),
  profile: () => import('../pages/profile'),
  settings: () => import('../pages/settings'),
  sources: () => import('../pages/sources'),
  support: () => import('../pages/support'),
  privacy: () => import('../pages/privacy'),
  licences: () => import('../pages/licences'),
  lost: () => import('../pages/lost'),
};

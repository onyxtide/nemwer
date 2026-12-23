/** What stands around the pages: the menu at the top or at the lower edge, and the foot. */
import { computed } from '@preact/signals';
import { setting } from '../lib/learn';
import type { RouteName } from '../lib/routes';
import { Icon, MenuIcon } from '../parts/icon';
import { Logo } from '../parts/logo';
import { day } from './learner';
import { begun, change, ready, settings } from './store';
import { IN_APP, REPOSITORY, SUPPORT_IS_OPEN } from './site';
import { view } from './router';

const PLACES = [
  { name: 'today', path: '/today', title: 'Today' },
  { name: 'subjects', path: '/subjects', title: 'Subjects' },
  { name: 'review', path: '/review', title: 'Review' },
  { name: 'profile', path: '/profile', title: 'Profile' },
] as const;

const HOME: Partial<Record<RouteName, string>> = { map: 'subjects', settings: 'profile' };
const current = computed(() => {
  const name = view.value?.route.name;
  return name && (HOME[name] ?? name);
});

/** The sun of the day as a small sign: it stands as high above the line as the part of the goal that is done. */
export const DaySun = ({ share, size = 30 }: { share: number; size?: number }) => (
  <svg class="icon" width={size} height={size} viewBox="0 0 32 32" aria-hidden="true">
    <clipPath id="day-sky">
      <path d="M0 0H32V21H0Z" />
    </clipPath>
    <circle class="nw-sun" clip-path="url(#day-sky)" cx="16" cy={31 - 20 * Math.min(1, share)} r="9.6" />
    <path d="M2 22.4H30" stroke="currentColor" stroke-width="2.6" stroke-linecap="round" />
  </svg>
);

export function isLight(): boolean {
  const { look } = settings.value;
  return look === 'light' || (look === 'device' && typeof matchMedia !== 'undefined' && matchMedia('(prefers-color-scheme: light)').matches);
}

function LookButton() {
  const light = ready.value && isLight();
  return (
    <button type="button" class="round" aria-label={light ? 'Dark look' : 'Light look'} title={light ? 'Dark look' : 'Light look'} onClick={() => change((now) => setting(now, { look: isLight() ? 'dark' : 'light' }))}>
      <Icon name="look" />
    </button>
  );
}

export function Header({ site }: { site: boolean }) {
  const { ideas, goal } = day.value;
  return (
    <header class={`header ${site ? 'site' : ''}`}>
      <div class="wrap header-row">
        <a class="home" href="/" aria-label="Nemwer, start page">
          <Logo height={42} />
        </a>
        <nav class="header-menu" aria-label="Main">
          {PLACES.map(({ name, path, title }) => (
            <a key={name} href={path} aria-current={current.value === name ? 'page' : undefined}>
              {title}
            </a>
          ))}
        </nav>
        <div class="header-end">
          <a class="header-day wait" href="/today">
            <DaySun share={goal ? ideas / goal : 1} />
            {goal ? `${ideas} of ${goal} today` : 'Today'}
          </a>
          <LookButton />
          {site && (
            <a class="button small phone" href={begun.value ? '/today' : '/subjects'}>
              {begun.value ? 'Go on' : 'Start learning'}
            </a>
          )}
        </div>
      </div>
    </header>
  );
}

/** The menu on a phone. */
export const Tabs = () => (
  <nav class="tabs" aria-label="Main">
    {PLACES.map(({ name, path, title }) => {
      const open = current.value === name;
      return (
        <a key={name} href={path} aria-current={open ? 'page' : undefined}>
          <MenuIcon name={name} open={open} />
          {title}
        </a>
      );
    })}
  </nav>
);

export const Footer = () => (
  <footer class="foot wrap">
    <p>Free for everyone, with no ads</p>
    <nav aria-label="About Nemwer">
      {SUPPORT_IS_OPEN && <a href="/support">Support Nemwer</a>}
      <a href="/sources">Sources</a>
      <a href="/licences">Licences</a>
      <a href="/privacy">Privacy</a>
      {!IN_APP && <a href={REPOSITORY}>GitHub</a>}
    </nav>
  </footer>
);

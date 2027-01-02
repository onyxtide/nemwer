/** The upper edge of a lesson: the way out, how far somebody is, the bookmark and the sources. */
import type { ComponentChildren } from 'preact';
import { Icon } from '../parts/icon';

export function Bookmark({ on, what, words = false, onClick }: { on: boolean; what: string; words?: boolean; onClick(): void }) {
  // the name says what stands on the button, so that it can also be pressed by voice
  const say = on ? 'Saved' : 'Save';
  return (
    <button type="button" class={`bookmark ${words ? 'link' : 'round'}`} aria-pressed={on} aria-label={`${say} ${what}`} title={say} onClick={onClick}>
      <Icon name="save" size={words ? 24 : 26} />
      {words && say}
    </button>
  );
}

interface Props {
  title: string;
  /** Where the X leads. */
  out: string;
  at: number;
  count: number;
  sources: string;
  children?: ComponentChildren;
}

export const Bar = ({ title, out, at, count, sources, children }: Props) => (
  <header class="bar">
    <div class="wrap bar-row">
      <a class="round" href={out} aria-label="Close the lesson" title="Close">
        <Icon name="close" />
      </a>
      <p class="bar-title">{title}</p>
      <div class="path" role="progressbar" aria-label="How far you are" aria-valuemin={1} aria-valuemax={count} aria-valuenow={at + 1} aria-valuetext={`Step ${at + 1} of ${count}`} style={{ '--at': count > 1 ? at / (count - 1) : 1 }}>
        <span class="path-sun" />
      </div>
      {children}
      <a class="link bar-sources" href={sources}>
        Sources
      </a>
    </div>
  </header>
);

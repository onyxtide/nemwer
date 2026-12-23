import art from '../../../design/logo/nemwer-logo-dark.svg?raw';

// The files for the dark and the light look differ in two colours, and both are colours of the look.
const drawing = art
  .replace(/<title>.*?<\/title>/s, '')
  .replace(' role="img" aria-label="Nemwer"', '')
  .replace(/ id="(bull|sun|name)"/g, '')
  .replace('fill="#E9B44C"', 'fill="var(--nw-gold)"')
  .replace('fill="#F3EBDD"', 'fill="var(--nw-ink)"')
  .replace(/>\s+</g, '><')
  .trim();

export const Logo = ({ height = 40 }: { height?: number }) => (
  <span class="logo" aria-hidden="true" style={{ height: `${height}px`, width: `${Math.round((height * 1688.1) / 480)}px` }} dangerouslySetInnerHTML={{ __html: drawing }} />
);

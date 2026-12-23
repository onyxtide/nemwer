import { newSigns, signs } from './signs';

/** The sign of a subject. Its disc is hollow until somebody has started. */
export const Sign = ({ subject, size = 50, begun = true }: { subject: string; size?: number; begun?: boolean }) => (
  <span class="icon sign" aria-hidden="true" style={{ width: `${size}px`, height: `${size}px` }} dangerouslySetInnerHTML={{ __html: (begun ? signs : newSigns)[subject] ?? '' }} />
);

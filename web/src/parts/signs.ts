/** The signs of the subjects. They are a file of their own, because not every page needs them. */
import { byName } from './svg';

export const signs = byName(import.meta.glob<string>('../../../design/signs/*.svg', { query: '?raw', import: 'default', eager: true }));
export const newSigns = byName(import.meta.glob<string>('../../../design/signs/new/*.svg', { query: '?raw', import: 'default', eager: true }));

/** The drawings of the design folder. They stand in the page itself, so that they take the colours of the look. */
import { byName } from './svg';

export const icons = byName(import.meta.glob<string>('../../../design/icons/*.svg', { query: '?raw', import: 'default', eager: true }));
export const suns = byName(import.meta.glob<string>('../../../design/icons/suns/*.svg', { query: '?raw', import: 'default', eager: true }));
export const menu = byName(import.meta.glob<string>('../../../design/icons/menu/*.svg', { query: '?raw', import: 'default', eager: true }));

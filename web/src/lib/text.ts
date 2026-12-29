/** Words around numbers and texts. */
import type { Block, Blocks, Piece } from './content';

const SMALL = ['no', 'one', 'two', 'three', 'four', 'five', 'six', 'seven', 'eight', 'nine', 'ten', 'eleven', 'twelve'];

export const small = (n: number): string => SMALL[n] ?? String(n);
export const capital = (text: string): string => text.charAt(0).toUpperCase() + text.slice(1);
export const thousands = (n: number): string => String(n).replace(/\B(?=(\d{3})+$)/g, ',');
export const plural = (n: number, one: string, many = `${one}s`): string => (n === 1 ? one : many);
export const count = (n: number, one: string, many?: string): string => `${thousands(n)} ${plural(n, one, many)}`;

/** How much of Nemwer is there, and nothing once every subject has lessons. */
export function soFar(subjects: { ready: number }[]): string {
  const ready = subjects.filter((one) => one.ready).length;
  if (ready === subjects.length) return '';
  return `${capital(small(ready))} of ${subjects.length} subjects ${ready === 1 ? 'has' : 'have'} lessons so far. The others are being written.`;
}

/** No space stands between a number and % or °, but one does before any other unit. */
export const withUnit = (value: string, unit: string | undefined): string => (unit ? `${value}${/^[%°]/.test(unit) ? '' : '\u00a0'}${unit}` : value);

export function list(items: string[]): string {
  if (items.length < 2) return items[0] ?? '';
  return `${items.slice(0, -1).join(', ')} and ${items.at(-1)}`;
}

function read(piece: Piece): string {
  switch (piece.type) {
    case 'text':
    case 'term':
      return piece.text;
    case 'strong':
    case 'emphasis':
      return piece.content.map(read).join('');
    case 'maths':
      return piece.say;
    case 'gap':
      return '…';
    case 'cite':
      return '';
  }
}

export const plainPieces = (pieces: Piece[]): string => pieces.map(read).join('').replace(/\s+/g, ' ').trim();

function readBlock(block: Block): string {
  if (block.type === 'paragraph') return plainPieces(block.content);
  if (block.type === 'formula') return block.say;
  return block.items.map(plainPieces).join(', ');
}

/** A text as words only: for reading aloud, for names of buttons and for descriptions. */
export function plain(blocks: Blocks): string {
  return blocks
    .map(readBlock)
    .filter(Boolean)
    .map((text, n, all) => (n < all.length - 1 && !/[.!?:…]$/.test(text) ? `${text}.` : text))
    .join(' ');
}

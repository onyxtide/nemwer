// @vitest-environment happy-dom
import { describe, expect, it } from 'vitest';
import { graph } from '../../../tools/player/graph.js';

const axis = (label: string, from: number, to: number) => ({ label, from, to, as: 'number', scale: 'linear' });
const plot = (more: object) => ({ alt: 'Waves', x: axis('Time', 0, 2), y: axis('Height', -2, 2), ...more });
const read = (svg: string) => new DOMParser().parseFromString(svg, 'image/svg+xml').documentElement;
const number = (one: Element, name: string) => Number(one.getAttribute(name));

describe('the names of the curves', () => {
  const three = plot({ curves: [{ label: 'Noise', y: 'cos(pi*x)' }, { label: 'Headphones', y: 'cos(pi*x + 1)', colour: 'gold' }, { label: 'Both together', y: '2*cos(pi*x)', colour: 'ember' }] });

  it('stand above the graph, in the order of the curves, each with a piece of its line', () => {
    const svg = read(graph(three));
    const names = [...svg.querySelectorAll('.name')];
    expect(names.map((one) => one.textContent)).toEqual(['Noise', 'Headphones', 'Both together']);
    const pieces = [...svg.querySelectorAll('.piece')];
    const curves = [...svg.querySelectorAll('.curve:not(.piece)')];
    for (const way of ['stroke', 'stroke-dasharray']) expect(pieces.map((one) => one.getAttribute(way))).toEqual(curves.map((one) => one.getAttribute(way)));
    const down = Number(svg.querySelector('g')!.getAttribute('transform')!.match(/translate\(0 (\d+)\)/)![1]);
    for (const one of names) expect(number(one, 'y')).toBeLessThan(down + 16);
    const [, , , height] = svg.getAttribute('viewBox')!.split(' ').map(Number);
    expect(height).toBe(280 + down);
  });

  it('start a new row when they do not fit into one', () => {
    const long = ['Without any friction', 'With some friction', 'With much friction'].map((label) => ({ label, y: 'x' }));
    const rows = new Set([...read(graph(plot({ curves: long }))).querySelectorAll('.name')].map((one) => number(one, 'y')));
    expect(rows.size).toBe(3);
  });

  it('take up no place when there are only points', () => {
    expect(read(graph(plot({ points: [{ x: '1', y: '1' }] }))).getAttribute('viewBox')).toBe('0 0 350 280');
  });
});

it('the name of a point stays inside the graph', () => {
  const named = (x: string) => [...read(graph(plot({ points: [{ x, y: '1', label: 'Highest' }] }))).querySelectorAll('text')].find((one) => one.textContent === 'Highest')!;
  expect(named('0.1').getAttribute('text-anchor')).toBeNull();
  expect(named('1.9').getAttribute('text-anchor')).toBe('end');
});

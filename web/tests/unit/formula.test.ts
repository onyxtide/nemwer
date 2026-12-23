import { describe, expect, it } from 'vitest';
import { mathml, preview, tidy } from '../../src/lib/formula';
import { evaluate, parse } from '../../../tools/runtime/expr.js';

const value = (text: string, symbols: string[], where: Record<string, number>) => evaluate(parse(tidy(text, symbols)), where);

describe('reading what people type', () => {
  it.each([
    ['2x', 6], ['xy', 12], ['2xy', 24], ['x y', 12], ['x(y+1)', 15], ['(x+1)(y+1)', 20], ['(x+1)y', 16], ['x2', 6], ['3×4', 12], ['3·4', 12], ['x − 1', 2], ['x²', 9], ['x³', 27],
    ['sin(x)', Math.sin(3)], ['sin x', Math.sin(3)], ['2x sin x', 6 * Math.sin(3)], ['2xsin(x)', 6 * Math.sin(3)], ['sin 2x + 1', Math.sin(6) + 1], ['sin x cos x', Math.sin(3) * Math.cos(3)],
    ['sin^2(x)', Math.sin(3) ** 2], ['sin^2 x', Math.sin(3) ** 2], ['√x', Math.sqrt(3)], ['√(x+1)', 2], ['2√x', 2 * Math.sqrt(3)], ['πx', 3 * Math.PI], ['2 pi x', 6 * Math.PI], ['e^x', Math.exp(3)], ['log(x)', Math.log10(3)], ['SIN(x)', Math.sin(3)],
    ['x^-1', 1 / 3], ['1/2x', 1.5], ['x!', 6], ['(x+1)!', 24], ['|x-5|', 2], ['choose(x, 2)', 3], ['max(x,y)', 4],
  ])('%s', (text, wanted) => expect(value(text, ['x', 'y'], { x: 3, y: 4 })).toBeCloseTo(wanted, 10));

  it('keeps names of several letters', () => {
    expect(value('v0 t', ['v0', 't'], { v0: 5, t: 2 })).toBe(10);
    expect(value('k_B T', ['k_B', 'T'], { k_B: 2, T: 3 })).toBe(6);
    expect(value('lambda t', ['lambda', 't'], { lambda: 2, t: 3 })).toBe(6);
    expect(value('λt', ['lambda', 't'], { lambda: 2, t: 3 })).toBe(6);
  });
  it('keeps capital and small letters apart, unless only one of them has a meaning', () => {
    expect(value('T/t', ['T', 't'], { T: 6, t: 3 })).toBe(2);
    expect(value('2^(-T)', ['t'], { t: 1 })).toBe(0.5);
  });
  it('leaves an unknown name as it is', () => {
    expect(tidy('q + 1', ['x'])).toContain('q');
  });
});

describe('showing a formula', () => {
  const plain = (text: string, symbols = ['x', 't']) => preview(text, symbols)?.replace(/<\/?m(row|n|i|o)>/g, '') ?? null;
  it.each([
    ['2^(-t)', '<msup>2−t</msup>'],
    ['1/2^t', '<mfrac>1<msup>2t</msup></mfrac>'],
    ['(x+1)/2', '<mfrac>x+12</mfrac>'],
    ['(x+1)^2', '<msup>(x+1)2</msup>'],
    ['2(x+1)', '2\u2062(x+1)'],
    ['2*3', '2×3'],
    ['sqrt(x)', '<msqrt>x</msqrt>'],
    ['x - (1 - t)', 'x−(1−t)'],
    ['x + (1 - t)', 'x+1−t'],
    ['-(x+1)', '−(x+1)'],
    ['pi x', 'π\u2062x'],
    ['abs(x)', '|x|'],
    ['x!', 'x!'],
  ])('%s', (text, wanted) => expect(plain(text)).toBe(wanted));
  it('shows a place for what is still missing', () => {
    expect(plain('2^')).toBe('<msup>2□</msup>');
    expect(plain('2^(')).toBe('<msup>2□</msup>');
    expect(plain('2^(-t')).toBe('<msup>2−t</msup>');
    expect(plain('1/')).toBe('<mfrac>1□</mfrac>');
    expect(plain('sin(')).toBe('sin\u2061(□)');
  });
  it('shows nothing for nothing, or for what cannot be read', () => {
    expect(plain('')).toBeNull();
    expect(plain('2 $')).toBeNull();
  });
  it('writes a whole element of MathML and lets no other tag in', () => {
    expect(mathml(parse('x'))).toBe('<math><mi>x</mi></math>');
    expect(preview('<b>', ['b'])).toBeNull();
  });
  it('writes small signs below and Greek letters', () => {
    expect(mathml(parse('v_0'))).toBe('<math><msub><mi>v</mi><mn>0</mn></msub></math>');
    expect(mathml(parse('lambda'))).toBe('<math><mi>λ</mi></math>');
  });
});

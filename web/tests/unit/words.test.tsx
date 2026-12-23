import { renderToString } from 'preact-render-to-string';
import { describe, expect, it } from 'vitest';
import type { Blocks } from '../../src/lib/content';
import { CardsHere, Inline, Words } from '../../src/parts/words';

const cards = { sources: '/learn/physics/light/sources', openSource() {}, openTerm() {} };
const text = (words: string) => ({ type: 'text' as const, text: words });
const cite = (source: number, evidence = 'a') => ({ type: 'cite' as const, source, evidence });
const paragraph = (...content: any[]): Blocks => [{ type: 'paragraph', content }];
const draw = (blocks: Blocks) =>
  renderToString(
    <CardsHere.Provider value={cards}>
      <Words blocks={blocks} />
    </CardsHere.Provider>,
  );

describe('the texts of a lesson', () => {
  it('lead from each number to its source', () => {
    expect(draw(paragraph(text('Light is fast.'), cite(2)))).toBe('<p>Light is fast.<a class="cite" href="/learn/physics/light/sources#source-2" aria-label="Source 2">2</a></p>');
  });
  it('show the same number only once side by side', () => {
    const html = draw(paragraph(text('One.'), cite(4, 'a'), cite(4, 'b'), cite(5), text(' Two.'), cite(4)));
    expect(html.match(/<a /g)).toHaveLength(3);
  });
  it('set two numbers apart, so that 2 and 1 are not read as 21', () => {
    const html = draw(paragraph(text('One.'), cite(2), cite(1), text(' Two.'), cite(3)));
    expect(html.match(/class="[^"]*"/g)).toEqual(['class="cite"', 'class="cite also"', 'class="cite"']);
  });
  it('mark words that can be looked up', () => {
    expect(draw(paragraph(text('A '), { type: 'term', text: 'qubit', term: 'qubit' }))).toBe('<p>A <span class="term" role="button" tabindex="0">qubit</span></p>');
  });
  it('read a formula out in words', () => {
    const html = draw([{ type: 'formula', tex: 'x', mathml: '<math><mi>x</mi></math>', say: 'x' }]);
    expect(html).toBe('<p class="formula"><span class="maths"><span aria-hidden="true"><math><mi>x</mi></math></span><span class="hidden">x</span></span></p>');
  });
  it('hold lists and words that stand out', () => {
    const html = draw([{ type: 'list', items: [[text('a')], [{ type: 'strong', content: [text('b')] }, { type: 'emphasis', content: [text('c')] }]] }]);
    expect(html).toBe('<ul class="dots"><li>a</li><li><strong>b</strong><em>c</em></li></ul>');
  });
  it('fill a gap with whatever belongs there', () => {
    const html = renderToString(<Words blocks={paragraph(text('A '), { type: 'gap', index: 1 })} gap={(n) => <b>{n}</b>} />);
    expect(html).toBe('<p>A <b>1</b></p>');
  });
});

describe('a text inside of a button', () => {
  it('has no links and no words to tap', () => {
    const html = renderToString(
      <CardsHere.Provider value={cards}>
        <Inline blocks={paragraph(text('A '), { type: 'term', text: 'qubit', term: 'qubit' }, cite(1))} />
      </CardsHere.Provider>,
    );
    expect(html).toBe('A qubit');
  });
  it('is one line, also with two paragraphs', () => {
    expect(renderToString(<Inline blocks={[...paragraph(text('One.')), ...paragraph(text('Two.'))]} />)).toBe('One. Two.');
  });
});

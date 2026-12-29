/** The texts of a lesson, with their sources, the words to look up and the formulas. */
import { createContext, type ComponentChildren } from 'preact';
import { useContext } from 'preact/hooks';
import type { Block, Blocks, Piece } from '../lib/content';

/** What opens when somebody taps a number, or a word with a dotted line. */
export interface Cards {
  /** The page with all sources. A number leads there as long as the page can't open anything itself. */
  sources: string;
  openSource(number: number, evidence: string[]): void;
  openTerm(id: string): void;
}
export const CardsHere = createContext<Cards | null>(null);

type Gap = (index: number) => ComponentChildren;

export const Maths = ({ mathml, say }: { mathml: string; say: string }) => (
  <span class="maths">
    <span aria-hidden="true" dangerouslySetInnerHTML={{ __html: mathml }} />
    <span class="hidden">{say}</span>
  </span>
);

function Cite({ pieces, at }: { pieces: Piece[]; at: number }) {
  const cards = useContext(CardsHere);
  const { source } = pieces[at] as Extract<Piece, { type: 'cite' }>;
  const same = (n: number) => {
    const piece = pieces[n];
    return piece?.type === 'cite' && piece.source === source;
  };
  if (!cards || same(at - 1)) return null; // two facts of one source, side by side, share one number
  let end = at;
  while (same(end + 1)) end++;
  const evidence = pieces.slice(at, end + 1).flatMap((piece) => (piece.type === 'cite' ? piece.evidence : []));
  const open = (event: MouseEvent) => {
    if (event.metaKey || event.ctrlKey || event.shiftKey) return;
    event.preventDefault();
    cards.openSource(source, evidence);
  };
  return (
    <a class={pieces[at - 1]?.type === 'cite' ? 'cite also' : 'cite'} href={`${cards.sources}#source-${source}`} aria-label={`Source ${source}`} onClick={open}>
      {source}
    </a>
  );
}

function Term({ id, children }: { id: string; children: string }) {
  const cards = useContext(CardsHere);
  if (!cards) return <>{children}</>;
  const open = () => cards.openTerm(id);
  // a real button can't break into two lines inside of a text
  return (
    <span
      class="term"
      role="button"
      tabIndex={0}
      onClick={open}
      onKeyDown={(event) => {
        if (event.key !== 'Enter' && event.key !== ' ') return;
        event.preventDefault();
        open();
      }}
    >
      {children}
    </span>
  );
}

const Pieces = ({ pieces, gap }: { pieces: Piece[]; gap?: Gap }) => (
  <>
    {pieces.map((piece, n) => {
      switch (piece.type) {
        case 'text':
          return piece.text;
        case 'strong':
          return (
            <strong>
              <Pieces pieces={piece.content} gap={gap} />
            </strong>
          );
        case 'emphasis':
          return (
            <em>
              <Pieces pieces={piece.content} gap={gap} />
            </em>
          );
        case 'maths':
          return <Maths mathml={piece.mathml} say={piece.say} />;
        case 'cite':
          return <Cite pieces={pieces} at={n} />;
        case 'term':
          return <Term id={piece.term}>{piece.text}</Term>;
        case 'gap':
          return gap?.(piece.index) ?? null;
      }
    })}
  </>
);

const Paragraph = ({ block, gap }: { block: Block; gap?: Gap }) => {
  switch (block.type) {
    case 'paragraph':
      return (
        <p>
          <Pieces pieces={block.content} gap={gap} />
        </p>
      );
    case 'list':
      return (
        <ul class="dots">
          {block.items.map((item) => (
            <li>
              <Pieces pieces={item} gap={gap} />
            </li>
          ))}
        </ul>
      );
    case 'formula':
      return (
        <p class="formula">
          <Maths mathml={block.mathml} say={block.say} />
        </p>
      );
  }
};

export const Words = ({ blocks, gap }: { blocks: Blocks; gap?: Gap }) => (
  <>
    {blocks.map((block) => (
      <Paragraph block={block} gap={gap} />
    ))}
  </>
);

const Line = ({ blocks }: { blocks: Blocks }) => (
  <>
    {blocks.map((block, n) => (
      <>
        {n > 0 && ' '}
        {block.type === 'paragraph' ? <Pieces pieces={block.content} /> : block.type === 'formula' ? <Maths mathml={block.mathml} say={block.say} /> : block.items.map((item, i) => <>{i > 0 && ', '}<Pieces pieces={item} /></>)}
      </>
    ))}
  </>
);

/** A short text without paragraphs. Inside of a button nothing else can be tapped, so there it has no links. */
export const Inline = ({ blocks, links = false }: { blocks: Blocks; links?: boolean }) =>
  links ? (
    <Line blocks={blocks} />
  ) : (
    <CardsHere.Provider value={null}>
      <Line blocks={blocks} />
    </CardsHere.Provider>
  );

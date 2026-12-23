/** The one thing to look at in a step: a drawing, a graph, a table or a figure. */
import { useContext } from 'preact/hooks';
import { graph } from '../../../tools/player/graph.js';
import type { Blocks, Credit as CreditFacts, Graph, Picture, Plot, Table, Visual as Shown } from '../lib/content';
import { byline, licence } from '../lib/works';
import { Inline, Words } from '../parts/words';
import { Box } from './box';
import { LessonHere } from './here';
import { Solid } from './solid';

/** Our own drawings stand in the page itself, so that they take the colours of the look. */
export const Drawing = ({ picture }: { picture: Picture }) =>
  picture.svg ? <span class="drawing" role="img" aria-label={picture.alt} dangerouslySetInnerHTML={{ __html: picture.svg }} /> : <img class="photo" src={picture.file} alt={picture.alt} />;

export const Curves = ({ plot, known }: { plot: Plot; known?: Record<string, unknown> }) => <span class="drawing" dangerouslySetInnerHTML={{ __html: graph(plot, known) }} />;

/** Who made a picture, right below it. Words that the owner asks for stay exactly as they are. */
export function Credit({ credit }: { credit: CreditFacts }) {
  const work = useContext(LessonHere)?.sources.find((one) => one.number === credit.source);
  if (!work) return null;
  const rights = licence(work.licence);
  return (
    <p class="credit">
      {credit.credit_line ?? (
        <>
          Picture from {work.link ? <a href={work.link}>{work.title}</a> : work.title}, {byline(work)}, {rights.link ? <a href={rights.link}>{rights.name}</a> : rights.name}.
        </>
      )}
      {credit.changes && ` ${credit.changes}`}
    </p>
  );
}

const Caption = ({ blocks }: { blocks: Blocks | undefined }) => (blocks?.length ? <Words blocks={blocks} /> : null);

const Rows = ({ table }: { table: Table }) => (
  <div class="table">
    <table>
      <thead>
        <tr>
          {table.columns.map((name) => (
            <th scope="col">{name}</th>
          ))}
        </tr>
      </thead>
      <tbody>
        {table.rows.map((cells) => (
          <tr>
            {cells.map((cell, n) =>
              n === 0 ? (
                <th scope="row">
                  <Inline blocks={cell} links />
                </th>
              ) : (
                <td>
                  <Inline blocks={cell} links />
                </td>
              ),
            )}
          </tr>
        ))}
      </tbody>
    </table>
  </div>
);

function Middle({ visual }: { visual: Shown }) {
  switch (visual.type) {
    case 'image':
      return <Drawing picture={visual} />;
    case 'graph':
      return <Curves plot={visual as Graph} />;
    case 'table':
      return <Rows table={visual} />;
    case 'model':
      return visual.model === 'schrodinger-cat' ? <Box animation={visual.animation} model={visual} /> : <Solid model={visual} />;
  }
}

export const Visual = ({ visual }: { visual: Shown }) => {
  const note = visual.type === 'model' ? visual.not_to_scale : undefined;
  const credit = visual.type === 'image' ? visual.credit : undefined;
  return (
    <figure class={`visual visual-${visual.type}`}>
      <Middle visual={visual} />
      {(visual.caption || note || credit) && (
        <figcaption>
          <Caption blocks={visual.caption} />
          {note && <p>{note}</p>}
          {credit && <Credit credit={credit} />}
        </figcaption>
      )}
    </figure>
  );
};

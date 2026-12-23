/** The animal of a chapter with its true story, and where to check it. */
import type { ChapterMap } from '../lib/content';
import type { Chapter } from '../lib/learn';
import { byline, published } from '../lib/works';
import { Animal, hasFigure } from './animal';
import { Icon } from './icon';
import { Sheet } from './sheet';

export function Story({ chapter: { animal }, now, onClose }: { chapter: Pick<ChapterMap, 'animal'>; now: Pick<Chapter, 'known' | 'total' | 'awake'>; onClose(): void }) {
  const link = animal.link ?? animal.source.link;
  return (
    <Sheet title={animal.name} onClose={onClose}>
      {hasFigure(animal.model) && <Animal model={animal.model} name={animal.name} known={now.known} total={now.total} awake={now.awake} class="story-animal" />}
      <p>{animal.story}</p>
      <p class="small soft story-source">
        {[animal.source.title, byline(animal.source), published(animal.source), animal.where].filter(Boolean).join('. ')}
      </p>
      {link && (
        <a class="link" href={link} target="_blank" rel="noopener">
          Read it there <Icon name="open-outside" size={20} />
        </a>
      )}
    </Sheet>
  );
}

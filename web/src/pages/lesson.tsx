import { query } from '../app/router';
import { REPOSITORY, SITE } from '../app/site';
import type { Lesson } from '../lib/content';
import { LEVEL_NAMES } from '../lib/content';
import type { Get } from '../app/data';
import { to } from '../lib/routes';
import { byline, licence } from '../lib/works';
import { plain } from '../lib/text';
import { Player } from '../player/player';

export interface Data {
  lesson: Lesson;
}

export const frame = 'none';

export async function load({ params, get }: { params: Record<string, string>; get: Get }): Promise<Data> {
  return { lesson: await get<Lesson>(`lessons/${params.subject}/${params.lesson}`) };
}

/** What search engines read about a lesson (schema.org/LearningResource). */
export function facts({ lesson }: Data): object {
  return {
    '@context': 'https://schema.org',
    '@type': 'LearningResource',
    name: lesson.title,
    description: lesson.goal,
    url: SITE + to.lesson(lesson.id),
    learningResourceType: 'Interactive lesson',
    about: lesson.subject.title,
    teaches: lesson.outcomes.map(plain),
    educationalLevel: lesson.level && LEVEL_NAMES[lesson.level],
    timeRequired: `PT${lesson.minutes}M`,
    inLanguage: lesson.language,
    isAccessibleForFree: true,
    license: licence(lesson.licence).link,
    provider: { '@type': 'Organization', name: 'Nemwer', url: SITE, sameAs: REPOSITORY },
    citation: lesson.sources.map((source) => ({ '@type': 'CreativeWork', name: source.title, author: byline(source), url: source.link })),
  };
}

export const head = (data: Data) => ({
  title: `${data.lesson.title} - Nemwer`,
  about: data.lesson.goal ?? data.lesson.chapter.title,
  facts: facts(data),
});

export default function LessonPage({ data }: { data: Data }) {
  return <Player lesson={data.lesson} known={query.value === '?known'} />;
}

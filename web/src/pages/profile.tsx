/** Your profile: one long page on a computer, or a hub with four dedicated screens on a phone. */
import { useEffect } from 'preact/hooks';
import { begunSubjects, loadBegun, sinking } from '../app/learner';
import { clock, state } from '../app/store';
import { mixUps, numbers, secondTries } from '../lib/learn';
import { to } from '../lib/routes';
import { skyOf } from '../lib/sky';
import { capital, count, small } from '../lib/text';
import { Icon } from '../parts/icon';
import { useWide } from '../parts/wide';
import { useLessons } from '../review/lessons';
import { AnimalsView } from '../profile/animals';
import { Arches, Herd, herdOf } from '../profile/arches';
import { HintsSection } from '../profile/hints';
import { BySubject, Calendar, Stats } from '../profile/progress';
import { SavedSection } from '../profile/saved';
import { SettingsPanel } from '../profile/settings-panel';

const TITLES: Record<string, [string, string]> = {
  progress: ['Your progress - Nemwer', 'Your calendar of suns, review score, and progress in every subject.'],
  hints: ['Hints for you - Nemwer', 'Ideas you mix up and questions to try again, made from your own answers.'],
  saved: ['Saved - Nemwer', 'Pictures, formulas, words, questions, notes, and sources you kept.'],
  animals: ['Your animals - Nemwer', 'Every chapter has an animal of raw stone that comes alive as you learn.'],
};

export const head = (_: unknown, params: Record<string, string>) => {
  const [title, about] = (params.part && TITLES[params.part]) || ['Your profile - Nemwer', 'Your suns, progress, hints, saved things, animals, and settings.'];
  return { title, about, listed: false };
};

export default function Profile({ params }: { params: Record<string, string> }) {
  useEffect(loadBegun, []);
  const wide = useWide(760);
  const now = state.value;
  const subjects = begunSubjects.value ?? [];
  const ideas = skyOf(now, clock.value);
  const { ideas: low } = sinking.value;
  const { ideas: totalIdeas } = numbers(now);
  const animals = herdOf(now, subjects, clock.value);
  const pairs = mixUps(now);
  const retries = secondTries(now);

  const lessonIds = [...new Set([...now.kept.map((item) => item.lesson), ...retries.map((item) => item.lesson), ...Object.keys(now.lessons)])];
  const { lessons } = useLessons(lessonIds);

  if (params.part === 'animals') return <AnimalsView begun={subjects} />;

  if (params.part === 'progress') {
    const up = Math.max(0, totalIdeas - low);
    return (
      <>
        <div class="sky first">
          <div class="wrap above page-top">
            <a class="link way-back" href="/profile">
              <Icon name="back" />
              Your profile
            </a>
            <h1 class="page-title">Your progress</h1>
            <p class="lead soft wait">
              {totalIdeas ? `${count(totalIdeas, 'idea')}. ${up} ${up === 1 ? 'is' : 'are'} up${low ? `, ${low} ${low === 1 ? 'is' : 'are'} sinking` : ''}.` : 'Your sky is waiting for its first sun.'}
            </p>
          </div>
          <div class="horizon" />
        </div>
        <div class="wrap profile-body wait">
          <Calendar state={now} now={clock.value} />
          <Stats state={now} />
          <BySubject state={now} subjects={subjects} now={clock.value} />
        </div>
      </>
    );
  }

  if (params.part === 'hints') {
    return (
      <>
        <div class="sky first">
          <div class="wrap above page-top">
            <a class="link way-back" href="/profile">
              <Icon name="back" />
              Your profile
            </a>
            <h1 class="page-title">Hints for you</h1>
            <p class="lead soft">Made from your own answers. Only you can see them.</p>
          </div>
          <div class="horizon" />
        </div>
        <div class="wrap profile-body wait">
          <HintsSection state={now} lessons={lessons} />
        </div>
      </>
    );
  }

  if (params.part === 'saved') {
    return (
      <>
        <div class="sky first">
          <div class="wrap above page-top">
            <a class="link way-back" href="/profile">
              <Icon name="back" />
              Your profile
            </a>
            <h1 class="page-title">Saved</h1>
            <p class="lead soft">Keep pictures, formulas, words, questions, notes, and sources here, and bring any of them back in your reviews.</p>
          </div>
          <div class="horizon" />
        </div>
        <div class="wrap profile-body wait">
          <SavedSection state={now} lessons={lessons} />
        </div>
      </>
    );
  }

  const name = now.settings.name.trim() || 'Your profile';
  const subtitle = totalIdeas
    ? `${count(totalIdeas, 'idea')} in your sky${low ? `, ${low} ${low === 1 ? 'is' : 'are'} sinking` : ''}`
    : 'Your sky is still empty. Every lesson adds a sun.';

  const awakeCount = animals.filter((item) => item.now.awake).length;
  const animalsLine = awakeCount
    ? `${capital(small(awakeCount))} awake${animals.length > awakeCount ? `, ${animals.length - awakeCount} in progress` : ''}`
    : animals.length
      ? `${capital(small(animals.length))} in progress`
      : 'Waiting in raw stone';

  const hintsLine =
    pairs.length || retries.length
      ? [pairs.length ? `${capital(small(pairs.length))} ${pairs.length === 1 ? 'pair' : 'pairs'} you mix up` : '', retries.length ? `${count(retries.length, 'question')} to retry` : '']
          .filter(Boolean)
          .join(', ')
      : 'None yet';

  const keptRem = now.kept.filter((item) => item.memory).length;
  const savedLine = now.kept.length ? `${count(now.kept.length, 'thing')}${keptRem ? `, ${keptRem} to remember` : ''}` : 'Nothing saved yet';

  return (
    <>
      <div class="sky first profile-sky">
        <div class="wrap above profile-top wait">
          <div class="profile-head">
            <div>
              <h1 class="page-title">{name}</h1>
              <p class="lead soft">{subtitle}</p>
            </div>
            {!wide && (
              <a class="round" href="/settings" aria-label="Settings">
                <Icon name="settings" size={26} />
              </a>
            )}
          </div>
          <div class="profile-stage">
            <Arches ideas={ideas} />
            <Herd animals={animals} />
          </div>
        </div>
        <div class="horizon" />
      </div>

      <div class="wrap profile-body wait">
        {!wide ? (
          <ul class="profile-hub">
            <li>
              <a href={to.profile('progress')}>
                <span class="hub-icon">
                  <Icon name="up" size={26} />
                </span>
                <span class="hub-words">
                  <strong>Progress</strong>
                  <span class="small soft">
                    {totalIdeas ? `${count(totalIdeas, 'idea')} in ${count(subjects.length || 1, 'subject')}` : 'Calendar and subjects'}
                  </span>
                </span>
                <Icon name="more" size={20} />
              </a>
            </li>
            <li>
              <a href={to.profile('hints')}>
                <span class="hub-icon">
                  <Icon name="hint" size={26} />
                </span>
                <span class="hub-words">
                  <strong>Hints</strong>
                  <span class="small soft">{hintsLine}</span>
                </span>
                <Icon name="more" size={20} />
              </a>
            </li>
            <li>
              <a href={to.profile('saved')}>
                <span class="hub-icon">
                  <Icon name="save" size={26} />
                </span>
                <span class="hub-words">
                  <strong>Saved</strong>
                  <span class="small soft">{savedLine}</span>
                </span>
                <Icon name="more" size={20} />
              </a>
            </li>
            <li>
              <a href={to.profile('animals')}>
                <span class="hub-icon">
                  <Icon name="flag" size={26} />
                </span>
                <span class="hub-words">
                  <strong>Animals</strong>
                  <span class="small soft">{animalsLine}</span>
                </span>
                <Icon name="more" size={20} />
              </a>
            </li>
          </ul>
        ) : (
          <>
            <div class="profile-two">
              <div>
                <Calendar state={now} now={clock.value} />
                <Stats state={now} />
              </div>
              <HintsSection state={now} lessons={lessons} />
            </div>
            <SavedSection state={now} lessons={lessons} />
            <BySubject state={now} subjects={subjects} now={clock.value} />
            <SettingsPanel />
          </>
        )}
      </div>
    </>
  );
}

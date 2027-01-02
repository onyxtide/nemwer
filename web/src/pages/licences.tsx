/** Licences for Nemwer's lessons, code, fonts and brand. */
import { IN_APP, REPOSITORY } from '../app/site';
import { Icon } from '../parts/icon';

export const frame = 'site';

export const head = () => ({
  title: 'Licences - Nemwer',
  about: 'Licences for the lessons, code, drawings, and fonts used on Nemwer.',
});

export default function LicencesPage() {
  return (
    <>
      <div class="sky first">
        <div class="wrap above page-top">
          <h1 class="page-title">Licences</h1>
          <p class="lead soft">You can copy, share and build on Nemwer’s lessons under open licences, and on its code under MITNC-1.1.</p>
        </div>
        <div class="horizon" />
      </div>

      <div class="wrap info-body">
        <section class="info-section">
          <h2 class="title">Lessons, curriculum, signs and drawings</h2>
          <p>
            Lessons, curriculum maps, subject signs, animals and drawings are licensed under{' '}
            <a href="https://creativecommons.org/licenses/by-sa/4.0/" target="_blank" rel="noopener">
              Creative Commons Attribution-ShareAlike 4.0 International (CC BY-SA 4.0)
            </a>
            . You may reuse and adapt them, including commercially, as long as you credit Nemwer and share your version under the same licence.
          </p>
          <p>
            A lesson that adapts a NonCommercial source is licensed under{' '}
            <a href="https://creativecommons.org/licenses/by-nc-sa/4.0/" target="_blank" rel="noopener">
              CC BY-NC-SA 4.0
            </a>{' '}
            instead, and cannot be used commercially. Every lesson’s Sources page states which licence applies to it.
          </p>
        </section>

        <section class="line info-section">
          <h2 class="title">Code</h2>
          <p>
            The website, checks, lesson player and build scripts are source-available under the{' '}
            <a href="https://github.com/the-shop/mitnc/blob/v1.1/LICENSE" target="_blank" rel="noopener">
              MIT + No Capture License (MITNC-1.1)
            </a>
            . Anyone other than an Excluded Party may use, modify, share and sell the code freely, including commercially.
          </p>
          {!IN_APP && (
            <p>
              <a class="link" href={REPOSITORY} target="_blank" rel="noopener">
                View the repository on GitHub <Icon name="open-outside" size={20} />
              </a>
            </p>
          )}
        </section>

        <section class="line info-section">
          <h2 class="title">Fonts and open-source tools</h2>
          <p>
            Nemwer uses the typefaces{' '}
            <a href="https://github.com/kosbarts/Commissioner" target="_blank" rel="noopener">
              Commissioner
            </a>{' '}
            and{' '}
            <a href="https://www.stixfonts.org/" target="_blank" rel="noopener">
              STIX Two
            </a>
            , both licensed under the{' '}
            <a href="https://openfontlicense.org/" target="_blank" rel="noopener">
              SIL Open Font License 1.1
            </a>
            . They are hosted by Nemwer itself so no request goes to a third-party font service.
          </p>
          <p>
            The website is built with open-source libraries including Preact, Vite, ts-fsrs, Three.js and model-viewer (MIT and Apache 2.0 licences).
          </p>
        </section>

        <section class="line info-section">
          <h2 class="title">Source works</h2>
          <p>
            Every textbook, course and research paper listed in <a href="/sources">Sources</a> keeps its own licence. Citations to works without an open licence back up factual claims without copying their text or pictures.
          </p>
        </section>

        <section class="line info-section">
          <h2 class="title">Tools by other scientists</h2>
          <p>
            Some chapters link to free tools that other scientists have made, with their permission. The tools stay on their own sites and keep their own licences:{' '}
            <a href="https://samwhittington.github.io/topological-space/" target="_blank" rel="noopener">
              Topological Space
            </a>{' '}
            by Sam Whittington (AGPL-3.0) and{' '}
            <a href="https://openscienceinfra.com/" target="_blank" rel="noopener">
              Open Science Infra
            </a>{' '}
            by James Lee (MIT).
          </p>
        </section>

        <section class="line info-section">
          <h2 class="title">Name, logo and brand figure</h2>
          <p>
            The Nemwer name, the Nemwer logo, and the Nemwer stone bull figure are not covered by the Creative Commons or MITNC-1.1 licences above.
          </p>
        </section>
      </div>
    </>
  );
}

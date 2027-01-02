/** Privacy: nothing leaves your browser, no account, no cookies, no analytics. */
import { CONTACT, IN_APP, REPOSITORY } from '../app/site';
import { Icon } from '../parts/icon';

export const frame = 'site';

export const head = () => ({
  title: 'Privacy - Nemwer',
  about: 'Nothing you learn leaves your browser. No account, no cookies, no tracking, and no ads.',
});

export default function PrivacyPage() {
  return (
    <>
      <div class="sky first">
        <div class="wrap above page-top">
          <h1 class="page-title">Privacy</h1>
          <p class="lead soft">Nothing you learn leaves your device. There is no account, no cookie and no counting of visitors.</p>
        </div>
        <div class="horizon" />
      </div>

      <div class="wrap info-body">
        <section class="info-section">
          <h2 class="title">What stays on your device</h2>
          <p>
            Your progress, review schedule, saved items, notes, display name and settings are stored only in your browser’s local storage under the key <code>nemwer</code>. Nemwer has no user accounts and never sends this data to a server.
          </p>
          <p>
            You can download a copy of your data, restore it on another device, or delete everything at any time in <a href="/settings">Settings</a>.
          </p>
        </section>

        <section class="line info-section">
          <h2 class="title">No cookies, no tracking, no adverts</h2>
          <p>
            Nemwer sets no cookies, runs no analytics, shows no adverts, and loads no scripts or fonts from third-party companies.
          </p>
        </section>

        <section class="line info-section">
          <h2 class="title">Hosting</h2>
          <p>
            This website is served by{' '}
            <a href="https://firebase.google.com/support/privacy" target="_blank" rel="noopener">
              Firebase Hosting (Google)
            </a>
            . Like any web host, Firebase receives your network address (IP address) and standard browser request headers when it delivers pages and files to you.
          </p>
        </section>

        <section class="line info-section">
          <h2 class="title">Links to other sites</h2>
          <p>
            When you open a link to an original textbook, research paper, licence, repository, or another scientist’s tool, you leave Nemwer and that site’s own privacy policy applies.
          </p>
        </section>

        <section class="line info-section">
          <h2 class="title">Questions</h2>
          <p>
            If you have a question about privacy on Nemwer, write to{' '}
            <a href={`mailto:${CONTACT}`}>{CONTACT}</a>
            {!IN_APP && ' or open an issue in the public repository'}.
          </p>
          {!IN_APP && (
            <p>
              <a class="link" href={`${REPOSITORY}/issues/new`} target="_blank" rel="noopener">
                Open an issue on GitHub <Icon name="open-outside" size={20} />
              </a>
            </p>
          )}
        </section>
      </div>
    </>
  );
}

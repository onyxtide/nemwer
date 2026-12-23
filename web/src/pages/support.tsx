/** Support Nemwer: stays closed until both Ko-fi and PayPal links are confirmed in site.ts (design/donations.md). */
import { useState } from 'preact/hooks';
import { GIVE, IN_APP, REPOSITORY, SITE, SUPPORT_IS_OPEN } from '../app/site';
import { count } from '../lib/text';
import { Icon } from '../parts/icon';

export const frame = 'site';

export const head = () => ({
  title: 'Support Nemwer',
  about: 'Nemwer is free for everyone, with no ads and no paid plans.',
  listed: SUPPORT_IS_OPEN,
});

const CENTS_PER_GB = 15;
const MB_PER_LESSON = 2;
const MAX_DOLLARS = 10;

export default function SupportPage() {
  const [dollars, setDollars] = useState(5);
  const [copied, setCopied] = useState('');

  const copyLink = async () => {
    try {
      await navigator.clipboard.writeText(SITE);
      setCopied('Copied. Paste it wherever you like.');
    } catch {
      setCopied(SITE);
    }
  };

  if (!SUPPORT_IS_OPEN || !GIVE) {
    return (
      <>
        <div class="sky first">
          <div class="wrap above page-top">
            <h1 class="page-title">Nemwer is free for everyone</h1>
            <p class="lead soft">No ads, no paid plans, nothing locked. Donations are not open yet, and you can already help without money.</p>
          </div>
          <div class="horizon" />
        </div>
        <div class="wrap info-body">
          <section class="info-section">
            <h2 class="title">Help without money</h2>
            <p>
              Tell us when you find a mistake in a lesson, suggest an open textbook, or show Nemwer to a friend.
            </p>
            <div class="lost-actions">
              <button type="button" class="button quiet" onClick={copyLink}>
                Copy the link
              </button>
              {!IN_APP && (
                <a class="link" href={REPOSITORY} target="_blank" rel="noopener">
                  Nemwer on GitHub <Icon name="open-outside" size={20} />
                </a>
              )}
            </div>
            <p class="small soft set-notice" role="status">
              {copied}
            </p>
          </section>
        </div>
      </>
    );
  }

  const lessons = Math.round(((dollars * 100) / CENTS_PER_GB) * (1000 / MB_PER_LESSON) / 100) * 100;
  const amount = dollars === 1 ? '1 US dollar' : `${dollars} US dollars`;

  return (
    <>
      <div class="sky first">
        <div class="wrap above page-top">
          <h1 class="page-title">Nemwer is free. Help it stay that way.</h1>
          <p class="lead soft">No ads, no paid plans, nothing locked. If it taught you something and you can spare a little, a gift keeps it going.</p>
          <div class="support-buttons">
            <div class="support-pay">
              <a class="button wide" href={GIVE.kofi} target="_blank" rel="noopener">
                Give on Ko-fi <Icon name="open-outside" size={20} />
              </a>
              <p class="small soft">You don’t need an account.</p>
            </div>
            <div class="support-pay">
              <a class="button wide" href={GIVE.paypal} target="_blank" rel="noopener">
                Give with PayPal <Icon name="open-outside" size={20} />
              </a>
              <p class="small soft">With your account or a card.</p>
            </div>
          </div>
        </div>
        <div class="horizon" />
      </div>

      <div class="wrap info-body">
        <section class="info-section">
          <h2 class="title">What happens next</h2>
          <p>A new page opens. You choose how much and pay there. Nemwer never sees your card.</p>
          <div class="support-slider">
            <label class="home-try-label" for="support-gift">
              Try it: a gift of {amount}
              <input
                id="support-gift"
                type="range"
                min="1"
                max={MAX_DOLLARS}
                step="1"
                value={dollars}
                aria-valuetext={amount}
                onInput={(event) => setDollars(Number(event.currentTarget.value))}
              />
            </label>
            <p aria-live="polite">
              Sending out one gigabyte, about {1000 / MB_PER_LESSON} lessons with their 3D figures, costs{' '}
              <a href="https://firebase.google.com/docs/hosting/usage-quotas-pricing" target="_blank" rel="noopener">
                {CENTS_PER_GB} cents
              </a>{' '}
              once the free part is used up. So this carries about <strong>{count(lessons, 'lesson')}</strong>.
            </p>
          </div>
        </section>

        <div class="support-grid line">
          <section>
            <h2 class="title">Where it goes</h2>
            <p>
              To the hosting, which grows with every learner, to the web address, and to Google Play, which asks for{' '}
              <a href="https://support.google.com/googleplay/android-developer/answer/6112435" target="_blank" rel="noopener">
                25 dollars once
              </a>
              .
            </p>
          </section>
          <section>
            <h2 class="title">What it never buys</h2>
            <p>More lessons, more hints or a badge. Everyone gets the same Nemwer, whether they give or not.</p>
          </section>
          <section>
            <h2 class="title">Help without money</h2>
            <p>
              Tell us when you find a mistake, improve a lesson on GitHub, or show Nemwer to a friend.
            </p>
            <p class="support-copy">
              <button type="button" class="button quiet" onClick={copyLink}>
                Copy the link
              </button>
            </p>
            <p class="small soft set-notice" role="status">
              {copied}
            </p>
          </section>
        </div>
        <p class="small soft support-charity">Nemwer is not a registered charity, so a gift is not tax-deductible.</p>
      </div>
    </>
  );
}

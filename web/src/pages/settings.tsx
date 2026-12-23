/** Settings: daily goal, look, lesson text size, reading aloud, less movement, and your local data. */
import { Icon } from '../parts/icon';
import { SettingsPanel } from '../profile/settings-panel';

export const head = () => ({
  title: 'Settings - Nemwer',
  about: 'Choose your daily goal, look, text size, reading aloud, less movement, and manage your local data.',
  listed: false,
});

export default function SettingsPage() {
  return (
    <>
      <div class="sky first">
        <div class="wrap above page-top">
          <a class="link way-back" href="/profile">
            <Icon name="back" />
            Your profile
          </a>
          <h1 class="page-title">Settings</h1>
          <p class="lead soft">Everything stays in this browser, with no account.</p>
        </div>
        <div class="horizon" />
      </div>
      <div class="wrap profile-body wait">
        <SettingsPanel heading={false} />
      </div>
    </>
  );
}

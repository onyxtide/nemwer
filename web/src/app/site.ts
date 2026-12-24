/** Facts about the site itself. */

export const SITE = 'https://nemwer.com';
export const REPOSITORY = 'https://github.com/onyxtide/nemwer';
export const CONTACT = 'contact@mariokade.com';

/** True in the build for the Android app. The store doesn't allow a link to donations there (design/donations.md). */
export const IN_APP = import.meta.env.VITE_APP === '1';

/** Plain links to donation pages (design/donations.md). Never embed third-party scripts or tracking pixels. */
export const GIVE: { kofi: string; paypal: string } | null = {
  kofi: 'https://ko-fi.com/mariokade',
  paypal: 'https://www.paypal.com/donate/?hosted_button_id=WET87U6YLULZG',
};
export const SUPPORT_IS_OPEN = GIVE !== null && !IN_APP;

/** Facts about the site itself. */

export const SITE = 'https://nemwer.com';
export const REPOSITORY = 'https://github.com/onyxtide/nemwer';

/** True in the build for the Android app. The store doesn't allow a link to donations there (design/donations.md). */
export const IN_APP = import.meta.env.VITE_APP === '1';

/** The page "Support Nemwer" and the links to it stay away until both addresses are here and its words are confirmed. */
export const GIVE: { kofi: string; paypal: string } | null = null;
export const SUPPORT_IS_OPEN = GIVE !== null && !IN_APP;

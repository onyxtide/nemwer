# Donations

Nemwer is free, has no adverts and no paid plans, and takes donations in two ways: Ko-fi and PayPal.

## Where the buttons are

Only on the website. The page "Support Nemwer" has one button for Ko-fi and one for PayPal, and the foot of the other pages leads to it. Lessons and reviews don't have that link.

The app has no donation button and no link to a page that has one, because of the rules of Google Play. Checked on 23 December 2026:

- Google allows donations through its own payments, or through others for organisations that are officially tax-exempt, such as registered charities. That is what Google told [AnkiDroid in August 2026](https://github.com/ankidroid/Anki-Android/issues/21656), based on its [payments policy](https://support.google.com/googleplay/android-developer/answer/9858738).
- One app was refused even for [a link to a project page that mentions donations](https://github.com/streetcomplete/StreetComplete/issues/3768).

So a page of the website that the app opens needs a version without the link to "Support Nemwer". If Nemwer becomes a registered charity one day, Google would allow a button in the app. A tip through Google's own payments could be added at any time.

## What a donation does

- It unlocks nothing: no lessons, no hints, no badge. The [rule for non-commercial sources](../sources/README.md#four-kinds-of-source) asks for this too.
- Nobody is asked for one in a pop-up, at the end of a lesson or in a message.
- Nemwer never sees a card number. Both buttons open the page of Ko-fi or PayPal, in a new tab.

## Before the page goes live

- [x] The two addresses of Ko-fi and PayPal are in place (plain links only, no scripts or tracking pixels).
- [x] The lines about where the money goes, and that Nemwer is not a registered charity, were confirmed by the owner on 24 December 2026 (along with the Ko-fi and PayPal links).
- [ ] The prices on the page are from 23 December 2026. Firebase, which hosts the website, sends out 10 GB a month for free and then asks for [0.15 US dollars per GB](https://firebase.google.com/docs/hosting/usage-quotas-pricing). Google Play asks for [25 US dollars once](https://support.google.com/googleplay/android-developer/answer/6112435).
- [ ] The page counts 2 MB for a lesson with its 3D figure, so a gigabyte is about 500 lessons and 5 dollars carry about 16,700. The example lesson has 1.3 MB. Measure again when there are more lessons.

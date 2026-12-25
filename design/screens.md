# The screens

The app for Android and the website have the same places, words and pictures. [`screens/`](screens/) holds a picture of every screen: [`app/`](screens/app/), [`web/`](screens/web/), [`exercises/`](screens/exercises/), and a few in the [light look](screens/light/). To try them out, download the repository and open `design/screens/pages/index.html` in a browser. What they show is an example: a learner in the first chapter of quantum mechanics, and for the profile the same learner a month later.

Some words here have another name in the files of the lessons. A **chapter** is a `unit`. An **idea** is one lesson together with the concepts that it teaches, and it is one sun.

## Four places

| Place | What it answers |
| --- | --- |
| **Today** | What do I do now? |
| **Subjects** | What is there, and what do I want to know? |
| **Review** | What am I about to forget? |
| **Profile** | What do I know, and what did I keep? |

In the app they are the menu at the lower edge, on the website the menu at the top.

## Today

<img src="screens/app/today.webp" alt="Today: the bull with two thirds of the sun between its horns, the next lesson and a review" width="200"> <img src="screens/app/subjects.webp" alt="Subjects: a search field and a grid of signs" width="200"> <img src="screens/app/search.webp" alt="Search: ideas about light from six subjects" width="200"> <img src="screens/app/map.webp" alt="The map of quantum mechanics with suns above the horizon and circles below it" width="200">

- The goal of the day is a number of ideas, three at first. The sun between the horns stands as high as the part that is done.
- Below it is exactly one next lesson with its subject and how long it takes, and one button. It is the lesson somebody left half way, or the next one on their map.
- If ideas are sinking, one line says how many and how long a review takes. If not, the line is not there.
- When the goal is reached, the title says "The sun is up. That was your day."

## Subjects and search

- All subjects are on one page as signs. On a phone, the areas at the top filter them. On the website they are grouped by area, and all fit on one screen.
- There is room for many more subjects, because a new one only adds a sign and a name.
- Search looks through subjects, ideas and their other names at the same time. Each result shows the sign of its subject, its title and its level. This is how somebody finds out that light belongs to six subjects.

## The map of a subject

<img src="screens/app/map-idea.webp" alt="A sheet with the idea The cat in the box: what it is about, ten minutes, what it builds on and where it leads" width="200"> <img src="screens/app/lesson.webp" alt="The first step of a lesson: the cat sits in its open box, which can be turned, with a few sentences below" width="200"> <img src="screens/app/lesson-right.webp" alt="A right answer: a golden panel rises from below and gives the reason" width="200"> <img src="screens/app/lesson-not-quite.webp" alt="An answer that was not quite right, with the reason and two buttons, Try again and Move on" width="200">

- Four levels: Foundations, Core, Advanced and Expert. Anybody can open any of them.
- One chapter at a time, with its question as the title, its animal, and a line such as "You know 3 of 8 ideas. Five more and the cat is complete."
- Each idea is a sun, and lines lead to it from what it builds on. Known ideas stand in the sky. Those that can be started now sit on the horizon in blue. The rest waits below.
- The last sun of a chapter is a checkpoint, which mixes everything from the chapter.
- A tap on an idea shows what it is about, how long it takes, what it builds on and where it leads. On a phone this is a sheet, on the website it stands next to the map.
- "I already know this" asks the questions of the lesson straight away. If the answers are right, the idea is learned.

## A lesson

- One step on each screen: a short text, one thing to look at or to move (such as turning the box around), and at most one question. One button at the lower edge leads on.
- The line at the top shows how far somebody is, with a sun that moves along it. Closing a lesson keeps the place.
- Small numbers in the text open the source of that fact. Words with a dotted line open their meaning.
- The bookmark saves the step.
- An everyday picture always says where it stops working. A spinning coin is only a bit like an atom.
- **Right:** a golden panel rises from below and gives the reason, because even a lucky guess should end in knowing why.
- **Not quite:** the panel says what went wrong with this very answer. Then somebody can try again or move on. Nothing is lost in either case.
- **Hint:** there are one or two for each question. The first points in the right direction, the second leads closer. The ones that somebody opened wait in the profile for a second try.

### The exercises

<img src="screens/exercises/choice.webp" alt="Choice: four small graphs, one of them right" width="160"> <img src="screens/exercises/predict.webp" alt="Predict: up, the same or down for each animal of a kelp forest" width="160"> <img src="screens/exercises/number.webp" alt="Number: how many minutes old is sunlight" width="160"> <img src="screens/exercises/formula.webp" alt="Formula: a field with keys for mathematics" width="160"> <img src="screens/exercises/fill.webp" alt="Fill: numbers to put into a chemical equation" width="160">

<img src="screens/exercises/order.webp" alt="Order: the life of a star" width="160"> <img src="screens/exercises/sort.webp" alt="Sort: animals into three groups" width="160"> <img src="screens/exercises/label.webp" alt="Label: names for the parts of a cell" width="160"> <img src="screens/exercises/spot.webp" alt="Spot: the changed letters in a gene" width="160"> <img src="screens/exercises/explore.webp" alt="Explore: an arrow to turn until a chance is reached" width="160">

- Every exercise works with taps alone. Nothing has to be dragged.
- The formula field takes typed text and has its own keys, so nobody needs to know how to type a power.
- "Check" is pale until there is an answer to check.

## The end of a lesson

<img src="screens/app/lesson-finished.webp" alt="The sun is up between the horns of the bull, next to the half polished cat, and the three things that were learned" width="200"> <img src="screens/app/review.webp" alt="Review: suns at different heights above the horizon, three of them sinking" width="200"> <img src="screens/app/review-answer.webp" alt="A review card with its answer and four buttons from Forgot to Easy" width="200"> <img src="screens/app/sources.webp" alt="The sources of a lesson with place and licence" width="200">

- The sun of the day rises, and one more part of the animal is polished.
- Then the things that were learned, each with a bookmark.
- "Next" leads on, and "That is enough for today" is right below it.

## Review

- Every known idea stands in the sky. Its height shows when it comes back: in a month, in a week, tomorrow, today.
- An idea has a few cards. It stands as high as the card that somebody is closest to forgetting.
- A card asks first and waits: "Say it in your own words first." Then it shows the answer with its source and asks how well they knew it. Forgot, Hard, Good and Easy each say when the card would come back.
- The timing comes from [FSRS](https://github.com/open-spaced-repetition/awesome-fsrs/wiki/The-Algorithm), an open model of memory. A card comes back when the chance that somebody still knows it has dropped to 90%. With the usual starting numbers of version 6, and "Good" each time, these are days 2, 13 and 59. The model learns from everybody's own answers.
- Being late has no penalty. FSRS counts the days that really passed.

## Sources

- Every work has a number, its authors, what it was used for, the exact place, its licence and a link to the original.
- Below that: what was changed, who made the lesson, whether an expert has checked it, and a button to report a mistake.
- On the website, the facts of the lesson stand on the left. A tap on a fact shows the work behind it.

## Profile

<img src="screens/app/profile.webp" alt="The profile: all suns in one sky above the bull, the finished cat and a half polished rabbit" width="200"> <img src="screens/app/profile-progress.webp" alt="Progress: a calendar of suns, the share of right reviews and every subject" width="200"> <img src="screens/app/profile-hints.webp" alt="Hints: two ideas that somebody mixes up, and questions to try again" width="200"> <img src="screens/app/profile-saved.webp" alt="Saved: pictures, formulas, words, questions and notes" width="200">

- **Progress.** A calendar with a whole sun for a day when the goal was reached and half a sun for a day with less. Then the share of right reviews, the time on a usual day, and every subject with a dot for each idea of the current chapter.
- **Hints.** Made only from the learner's own answers: ideas that they mix up, with one minute of practice that shows the difference, what they forget faster than the rest, and the questions where they opened a hint.
- **Saved.** Pictures, formulas, words, questions, notes and sources. A sun on a card means "remember this", and then it comes back in the reviews.
- **Animals.** The finished ones first, then the ones in progress, then the raw stones. Each tells its story, and a finished one can be turned round.
- **Settings.** The goal, a reminder (off until somebody turns it on), the look, the size of the text in lessons, reading aloud, less movement, and the learner's own data.
- Everything is stored on the device, without an account. Somebody who wants the same progress on several devices can turn that on. All data can be downloaded and deleted.

## The website

<img src="screens/web/home.webp" alt="The home page: Real knowledge, free for everyone" width="270" align="top"> <img src="screens/web/map.webp" alt="The map of a subject with the chosen idea next to it" width="270" align="top"> <img src="screens/web/profile.webp" alt="The profile on one long page" width="270" align="top">

- The home page explains Nemwer by letting people try it: lower the sun, shut the box, learn eight ideas. Somebody who has learned here before starts at Today.
- In a wide window, lessons, sources and the map have two columns. In a narrow one they look like the app.
- The profile is one long page instead of five screens.
- The foot of a page links to "Support Nemwer". Lessons and reviews don't have a foot. [Donations](donations.md) says why the app doesn't have that link at all.

## On Android

<img src="screens/boards/android.webp" alt="Two Android phones. On one the menu fills the lower edge. On the other a page shrinks on the way back, and the page behind it is already visible" width="800">

| | How it works in the app |
| --- | --- |
| Menu | Fills the lower edge, with a [pill behind the open entry](https://m3.material.io/components/navigation-bar/overview) |
| Going back | Swipe in from either side. The page behind is [visible before the finger lets go](https://developer.android.com/design/ui/mobile/guides/patterns/predictive-back) |
| Least size to tap | [48 × 48 dp](https://support.google.com/accessibility/android/answer/7101858) |
| Text size, less motion, screen reader | From the settings of the phone |

Everything else is the same as on the website.

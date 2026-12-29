<h1>
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="design/logo/nemwer-logo-dark.svg">
    <img src="design/logo/nemwer-logo.svg" alt="Nemwer" width="360">
  </picture>
</h1>

[![Code License: MITNC-1.1](https://img.shields.io/badge/Code_License-MITNC--1.1-red.svg)](https://github.com/the-shop/mitnc/blob/v1.1/LICENSE)

**Free, game-like lessons in maths, science, medicine and engineering, built from openly licensed textbooks and research.**

Nemwer (pronounced "nem", to rhyme with *gem*, plus "where") turns established knowledge into interactive lessons that can go as deep as a university course. It will be free for everyone, as an app and as a website, and every lesson will credit the sources it was built from.

> [!NOTE]
> Work started in December 2026. The first 39 lessons can be played at [nemwer.com](https://nemwer.com): full opening units in quantum mechanics, computer science, AI and machine learning (two units), ecology, microbiology and immunology, Earth science and robotics, plus the start of quantum computing. The [source catalogue](sources/), the [design](design/) and the [lesson format](docs/format.md) are ready, and the maps and lessons of the other subjects are being written.
>
> Taking over the work, or wondering what is on the way? [HANDOFF.md](HANDOFF.md) says where everything stands.

## What the lessons will be like

- **You learn by doing.** Lessons are built around puzzles, questions and interactive models instead of long lectures.
- **They can go deep.** A subject starts with the basics and continues to the level taught at universities and medical schools.
- **You can see where everything comes from.** Each lesson lists its sources, their authors and their licences, and every claim points to one of them.
- **They stick to settled knowledge.** Preprints and disputed findings are not taught as fact.

## Subjects

| Area | Subjects |
| --- | --- |
| Maths and physics | Mathematics, physics, quantum mechanics |
| Computing | Computer science, AI and machine learning, quantum computing |
| Earth and space | Earth science, astrophysics, space science |
| Chemistry | Chemistry, biochemistry, biophysics |
| Life sciences | Biology, cell biology, genetics, neuroscience, bioinformatics, marine biology, botany, zoology, ecology, microbiology and immunology |
| Medicine | Medicine, pharmacology |
| Applied sciences | Engineering, robotics, agriculture |

## Plan and progress

Each stage builds on the one before it.

| Stage | What it produces | Folder | State |
| --- | --- | --- | --- |
| 1. Sources | A catalogue of open textbooks, courses and papers for every subject, with each licence checked | [`sources/`](sources/) | First version ready |
| 2. Design | The logo, then the design of the app and the website | [`design/`](design/) | First version ready |
| 3. Curriculum | What each subject teaches, and in what order | [`curriculum/`](curriculum/) | Eleven maps ready, the others are being written |
| 4. Lessons | The lessons, drafted by AI agents that work only from the catalogued sources | [`lessons/`](lessons/) | 39 ready, including eight full units across seven subjects |
| 5. Website and app | The website (and later the Android app built from the same code) | [`web/`](web/) | The website is online at [nemwer.com](https://nemwer.com), the app comes next |

## What Nemwer leaves out

Nemwer explains how things work. It does not tell anyone what to do, so it leaves out:

- medical, legal and financial advice, including doses and treatment plans
- step-by-step instructions for operations, lab work and experiments

If you have a question about your own health, ask a doctor or a pharmacist.

## Help out

Do you know a good open textbook, or have you found a mistake? [Open an issue](https://github.com/onyxtide/nemwer/issues/new). To add something yourself, read [CONTRIBUTING.md](CONTRIBUTING.md) first. It covers which sources can be used, how to credit them and what a lesson may contain.

## Licences

| What | Licence |
| --- | --- |
| Code | [MIT + No Capture License (MITNC-1.1)](LICENSE) (source-available) |
| Lessons, curriculum, source catalogue and other written content | [CC BY-SA 4.0](LICENSE-CONTENT) |

The code is source-available under [MITNC-1.1](https://github.com/the-shop/mitnc) (not OSI Open Source): anyone other than an Excluded Party may use, copy, modify, share and sell it freely, including commercially.

You can reuse and change the content, including commercially, as long as you credit Nemwer and share your version under the same licence. A lesson adapted from a source that forbids commercial use is the exception: it is marked CC BY-NC-SA 4.0 and cannot be used commercially.

The works listed in the source catalogue keep their own licences. The Nemwer name and logo are not covered by either licence.

## The name

*Nem-wer* is an ancient Egyptian name for the [Mnevis bull](https://en.wikipedia.org/wiki/Mnevis), the sacred bull of Heliopolis. It is often shown wearing a sun disc, which is why the logo is a bull with the sun between its horns.

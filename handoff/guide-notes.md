# Notes on the guide that Mario found

On 22 December 2026 Mario sent a long text from elsewhere about building such a platform. It names no sources, so its claims were treated as ideas to check. The text itself isn't here, because its author and licence are unknown. This is what it proposes and what became of it.

| It proposes | What Nemwer does |
| --- | --- |
| Open textbooks for the basics, papers for the frontier | The [source catalogue](../sources/README.md) is built this way |
| A licence check before a source is used | Every source has a record with `licence`, `use` and `ai_terms`, and `nemwer check` refuses what isn't allowed |
| Facts are free, wording is not: study NoDerivatives and closed works, but write everything new | The `cite-only` sources |
| The origin of every claim, stored with each card | Each step and card cites records with the exact place |
| Regular checks for retracted papers | `uv run nemwer online` and `python3 sources/build.py retractions`, also on GitHub |
| Settled knowledge first, new findings marked as open | `unsettled: true` in a step, and the rules in [CONTRIBUTING.md](../CONTRIBUTING.md) |
| A graph of concepts that need each other | `needs` and `related` in the [curriculum maps](../docs/format.md) |
| Interactive exercises beyond multiple choice | [Ten kinds of exercise](../docs/exercises.md) |
| Answers in mathematics checked by a program, not by a language model | SymPy in the checks, and `tools/runtime/mark.js` in the app |
| Spaced repetition with FSRS | The review page of the website uses `ts-fsrs` |
| Drafts stay drafts until sources and an expert have confirmed them | Independent readers for every lesson, and a qualified person for medicine and pharmacology |
| A hard line between how something works and how to do it, with an automatic check before publishing | The safety words in `nemwer check`, and one question for every reader |
| Two subjects first | Mario decided against it. All subjects go on in parallel |

## What was checked

The sections on sources and copyright were compared with the owners' own pages and are mostly right. These points were not:

- CK-12 is stricter than the guide says. It allows no use with AI at all.
- PubMed Central no longer offers its files by FTP. They are now in the AWS bucket `pmc-oa-opendata`.
- OpenStax wants to be asked before AI products use its books, which the guide leaves out.
- CC BY-SA and CC BY-NC-SA sources can't be mixed in one lesson, which it leaves out too.

The sections on lessons, safety and scope were not checked. Take them as opinions.

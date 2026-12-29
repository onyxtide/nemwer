# Nemwer — Instructions for agents

Free, game-like lessons built from openly licensed sources. This repository is public.

- Taking over the project? Start with [HANDOFF.md](HANDOFF.md) and [handoff/decisions.md](handoff/decisions.md).
- Making a curriculum map or lessons? Follow [docs/subject-guide.md](docs/subject-guide.md) from top to bottom.
- Looking something up? [docs/format.md](docs/format.md) has every field, [docs/exercises.md](docs/exercises.md) every exercise, and [docs/app-data.md](docs/app-data.md) what the app gets.
- [CONTRIBUTING.md](CONTRIBUTING.md) says which sources can be used and what never goes into a lesson. Those rules win over everything else here.

## Commands

```sh
uv sync && npm ci --prefix tools/runtime   # once
uv run nemwer check                        # every map, lesson, source record and 3D model
uv run nemwer check <subject>/<lesson>     # one lesson
uv run pytest                              # the tools
```

## Rules for agents

These rules hold for every agent, whatever model it runs on.

- Change only the folders of your own subject. New source records and 3D models are welcome, but don't change those of others. The guide names [the one exception](docs/subject-guide.md#what-is-yours).
- Don't change `tools/`, `docs/`, `design/`, `curriculum/subjects.yaml` or another subject unless that is your task.
- Never write a claim from memory. Open the source, and note where it says so.
- Never edit `review.yaml` by hand, and never answer a review sheet for a lesson you wrote.
- Never commit keys, personal data, or files with an unknown licence.
- Write tools test first, and keep them in Python or plain JavaScript without a build step.

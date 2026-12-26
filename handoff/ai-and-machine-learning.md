# Handoff: AI and machine learning

State on 26 December 2026. The subject is new. It has its entry in [`curriculum/subjects.yaml`](../curriculum/subjects.yaml) and its sign, a small neural network. There is no map yet.

## What it teaches

Learning from examples, neural networks, language models, reinforcement learning, how well a model does on new cases, and its limits and fairness.

**From mathematics**, whose map isn't merged, comes the unit `machines-that-learn`: `classification`, `neural-networks`, `backpropagation`, `universal-approximation`, `kernel-methods`, `attention-mechanism`, `generalisation-puzzle`. The merged map of quantum computing links to `mathematics/neural-networks`, so give that idea `aliases: [mathematics/neural-networks]`.

**Leave to others:** statistics, regression, overfitting and gradient descent (mathematics), algorithms and their speed (computer science), models of the brain (neuroscience), robots that learn to move (robotics), predicting the shape of proteins (bioinformatics).

## What to watch

- The field moves fast, and much of it appears as preprints. Teach what textbooks and reviews agree on. Newer claims can only appear as open questions, in a step with `unsettled: true`.
- Leave out rankings of products and companies. They are out of date within months.
- Many well-known papers can be read by everybody but carry no open licence. Such a paper can be cited, and nothing in it can be adapted. The record of each source says which it is.

## Next steps, in order

1. **Start from the sources.** They were catalogued on 26 December 2026, each with its licence. [The subject's page](../sources/subjects/ai-and-machine-learning.md) names books and courses to begin with, work packages, the gaps, and what to watch out for. Read a paper itself, and its licence, before you build on it.
2. Read [the subject guide](../docs/subject-guide.md), [the format](../docs/format.md) and [CONTRIBUTING.md](../CONTRIBUTING.md). They win over everything here.
3. List the concepts for all four levels, starting from the contents of two or three of the best books in the catalogue. Search with `uv run nemwer find` before you add one.
4. Group them into units, each with an animal that no other subject has. [animals.md](animals.md) lists those that are taken.
5. Write `curriculum/ai-and-machine-learning/map.yaml` with `complete: true` and one file for each unit. Run `uv run nemwer check ai-and-machine-learning`.
6. Give the map to an independent reader, record the form, repair, and open a pull request with the map alone.
7. Write the lessons unit by unit, after the pattern of `first-look` in quantum mechanics.

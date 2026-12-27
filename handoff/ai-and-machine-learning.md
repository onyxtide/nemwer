# Handoff: AI and machine learning

State on 27 December 2026. The map is complete, and no lesson is written yet. The subject's sign is a small neural network.

## What is there

36 units with 209 concepts, 155 lessons and 36 checkpoints, each unit with an animal of its own.

| Level | Units |
| --- | --- |
| Foundations | `machines-that-seem-clever`, `learning-from-examples`, `right-or-wrong`, `numbers-all-the-way`, `talking-with-machines`, `when-examples-mislead`, `machines-and-us` |
| Core | `finding-a-way-by-search`, `knowledge-and-rules`, `reasoning-in-doubt`, `preparing-data`, `fitting-a-model`, `judging-a-model`, `many-heads`, `order-without-labels`, `a-network-learns`, `training-deep`, `machines-that-see`, `words-in-order`, `learning-by-reward` |
| Advanced | `borders-curves-and-doubt`, `paying-attention`, `growing-a-language-model`, `from-words-to-deeds`, `learning-without-teachers`, `machines-that-invent`, `learning-to-play-and-win`, `networks-for-shapes`, `opening-the-black-box`, `sturdy-and-discreet`, `fair-machines`, `safe-machines`, `behind-the-machines` |
| Expert | `why-does-it-work`, `brains-and-machines`, `causes-and-discoveries` |

`curriculum/ai-and-machine-learning/review.yaml` keeps what the independent readers wrote. Their small remarks often name what a lesson should add.
One to settle before its lesson is written: in `memorised-data`, only the noise has a price. Removing copies usually costs nothing.

## Where the sources come from

Mario decided on 27 December 2026: papers come only from his audited list, and the open textbooks and courses in the catalogue can still teach the basics. So every paper on this map is on that list.

- Most ideas rest on *Dive into Deep Learning*, Google's Machine Learning Crash Course, the scikit-learn user guide, the CS231n notes and the UvA deep learning tutorials.
- Search, planning, knowledge and doubt rest mainly on *Artificial Intelligence* by Poole and Mackworth. That book can only be cited, so those lessons need words and drawings of their own.
- About 30 papers on [the subject's page](../sources/subjects/ai-and-machine-learning.md) aren't on Mario's list, among them those by Turing, LeCun, Rumelhart and Vaswani. The map doesn't name them.
- For nine of the new records the publisher's site was down or refused programs. The text was read in the arXiv copy, and the licence comes from the publisher's entry at Crossref. Their records say `publisher-deposit`: duan, frolov, han, mao, mumuni, said, sun, wang-multi-modal and xu-adversarial. Read the licence in the articles themselves after 3 January 2027, when Springer Nature is back.

## Borders

- **Mathematics** teaches statistics, regression, overfitting and gradient descent. Seven of its ideas live here now with their old address as an alias: `classification`, `neural-networks`, `backpropagation`, `universal-approximation`, `kernel-methods`, `attention-mechanism`, `generalisation-puzzle`.
- **Computer science** teaches algorithms and their speed, local search, evolutionary algorithms, SAT solvers, graphics processors, differential privacy, and the grammar of programming languages.
- **Robotics** teaches learning by imitation, stereo vision, planning the path of a robot, and the step from simulation to reality.
- **Engineering** plans the Kalman filter, which follows a moving thing through noisy measurements.
- **Neuroscience** teaches models of the brain, and **bioinformatics** the shape of proteins.

Many links lead to maps that aren't merged yet. `nemwer check` calls them `map/waiting`. Look at them again when those maps arrive.

## Ideas for later

The readers or the textbooks name them, and the map doesn't teach them yet:

- graph networks that blur their data when they get deep. No good open source was found.
- the grammar of everyday language, topic models, machines that speak
- programs that reason with chances, and drawing close to a chance that can't be worked out exactly (variational inference), unless mathematics teaches it
- ranges that keep their promise (conformal prediction)

## What to watch

- The field moves fast. Teach what textbooks and reviews agree on. Newer claims can only appear as open questions, in a step with `unsettled: true`.
- Leave out rankings of products and companies. They are out of date within months.
- Attacks on models appear only so that a learner sees why defences work. No lesson says how to carry one out.

## Next steps, in order

1. Read [the subject guide](../docs/subject-guide.md), [the format](../docs/format.md) and [CONTRIBUTING.md](../CONTRIBUTING.md). They win over everything here.
2. Write the first unit, `machines-that-seem-clever`, after the pattern of `first-look` in quantum mechanics.
3. `learning-from-examples`, `finding-a-way-by-search` and `a-network-learns` lend themselves best to pieces that a learner can play with: dots to sort, a maze to search, a small network to train.

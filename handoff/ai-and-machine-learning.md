# Handoff: AI and machine learning

State on 2 January 2027. The map is complete, and the first three units have their lessons. The subject's sign is a small neural network.

## What is there

36 units with 209 concepts, 155 lessons and 36 checkpoints, each unit with an animal of its own.

| Level | Units |
| --- | --- |
| Foundations | `machines-that-seem-clever`, `learning-from-examples`, `right-or-wrong`, `numbers-all-the-way`, `talking-with-machines`, `when-examples-mislead`, `machines-and-us` |
| Core | `finding-a-way-by-search`, `knowledge-and-rules`, `reasoning-in-doubt`, `preparing-data`, `fitting-a-model`, `judging-a-model`, `many-heads`, `order-without-labels`, `a-network-learns`, `training-deep`, `machines-that-see`, `words-in-order`, `learning-by-reward` |
| Advanced | `borders-curves-and-doubt`, `paying-attention`, `growing-a-language-model`, `from-words-to-deeds`, `learning-without-teachers`, `machines-that-invent`, `learning-to-play-and-win`, `networks-for-shapes`, `opening-the-black-box`, `sturdy-and-discreet`, `fair-machines`, `safe-machines`, `behind-the-machines` |
| Expert | `why-does-it-work`, `brains-and-machines`, `causes-and-discoveries` |

**Lessons so far:** three units. The first two have four lessons and a checkpoint each, and the third has three and a checkpoint. A mechanical tortoise runs through all of them, after the machines of W. Grey Walter. In the lessons it is a drawing.

| Unit | Lessons | What runs through it |
| --- | --- | --- |
| `machines-that-seem-clever` | `what-counts-as-clever`, `told-or-shown`, `can-you-tell`, `easy-for-whom`, `machines-that-seem-clever-checkpoint` | The tortoise finds out what machines find easy and hard |
| `learning-from-examples` | `name-that-penguin`, `ask-the-neighbours`, `draw-the-border`, `twenty-questions`, `learning-from-examples-checkpoint` | The tortoise learns to tell three species of penguin apart, from a list with 344 birds |
| `right-or-wrong` | `an-honest-exam`, `two-kinds-of-mistake`, `better-than-guessing`, `right-or-wrong-checkpoint` | The tortoise opens a school, guards the eggs of a magpie, and goes shopping at a fair of machines |

The fourth unit, `numbers-all-the-way`, can build on what these three have shown: features and labels, training, validation and test sets, false alarms and misses, accuracy and its trap, and the baseline.

`curriculum/ai-and-machine-learning/review.yaml` keeps what the independent readers wrote. Their small remarks often name what a lesson should add.
One to settle before its lesson is written: in `memorised-data`, only the noise has a price. Removing copies usually costs nothing.

## Where the sources come from

Mario decided on 27 December 2026: papers come only from his audited list, and the open textbooks and courses in the catalogue can still teach the basics. So every paper on this map is on that list.

- Most ideas rest on *Dive into Deep Learning*, Google's Machine Learning Crash Course, the scikit-learn user guide, the CS231n notes and the UvA deep learning tutorials.
- Search, planning, knowledge and doubt rest mainly on *Artificial Intelligence* by Poole and Mackworth. That book can only be cited, so those lessons need words and drawings of their own.
- About 30 papers on [the subject's page](../sources/subjects/ai-and-machine-learning.md) aren't on Mario's list, among them those by Turing, LeCun, Rumelhart and Vaswani. The map doesn't name them.
- For nine of the new records the publisher's site was down or refused programs. The text was read in the arXiv copy, and the licence comes from the publisher's entry at Crossref. Their records say `publisher-deposit`: duan, frolov, han, mao, mumuni, said, sun, wang-multi-modal and xu-adversarial. Read the licence in the articles themselves after 3 January 2027, when Springer Nature is back.
- *Dive into Deep Learning* has two records. Since December 2026, d2l.ai shows the second edition, by Alexander J. Smola, and the lessons cite `smola-dive-into-deep-learning`. The map still names the first edition, `zhang-dive-into-deep-learning`. When you write a lesson, open the page anew and cite the second edition: places and wording have moved.
- royalsociety.org often refuses programs, and a reader then can't confirm a claim. Name the page, the column and the paragraph, so that anybody with the PDF finds it. The International AI Safety Report is on arXiv too (2602.21012), with page numbers.

## Borders

- **Mathematics** teaches statistics, regression, overfitting and gradient descent. Seven of its ideas live here now with their old address as an alias: `classification`, `neural-networks`, `backpropagation`, `universal-approximation`, `kernel-methods`, `attention-mechanism`, `generalisation-puzzle`.
- **Computer science** teaches algorithms and their speed, local search, evolutionary algorithms, SAT solvers, graphics processors, differential privacy, and the grammar of programming languages.
- **Robotics** teaches learning by imitation, stereo vision, planning the path of a robot, and the step from simulation to reality.
- **Engineering** plans the Kalman filter, which follows a moving thing through noisy measurements.
- **Neuroscience** teaches models of the brain, and **bioinformatics** the shape of proteins.

Links to the maps of mathematics, neuroscience and bioinformatics still wait, because those maps aren't complete. `nemwer check` calls them `map/waiting`. Look at them again when those maps arrive.

## Ideas for later

The readers or the textbooks name them, and the map doesn't teach them yet:

- graph networks that blur their data when they get deep. No good open source was found.
- the grammar of everyday language, topic models, machines that speak
- programs that reason with chances, and drawing close to a chance that can't be worked out exactly (variational inference), unless mathematics teaches it
- ranges that keep their promise (conformal prediction)

## What to watch

- The field moves fast. Teach what textbooks and reviews agree on. Newer claims can only appear as open questions, in a step with `unsettled: true`.
- Leave out rankings of products and companies. They are out of date within months.
- The readers of the first three units marked these things most often. Write them right from the start:
  - a summary or a claim that says a little more than its source, or a place that is off by one paragraph
  - "you" or "everybody" for seeing, hearing or walking. Many learners can't do one of these, so write "many people" or "for a waiter".
  - a reply to a wrong answer that names the right one, or that says where another word belongs
  - a wrong answer that is tempting for a good reason, while its reply doesn't meet that reason
  - a general reply (`otherwise`) that leads somebody straight back to the same wrong number
  - two tiles of a word puzzle that could change places, and a card to sort that fits a second group as well
  - a word such as "many", "usually" or "tries to" that the source has, and the recap or the card has lost
- Two steps of a unit must not contradict each other. Where accuracy has just been called the wrong number, a later step can't judge a machine by right answers alone, unless only those count there.
- In a drawing with numbers on its parts, keep each named group outside of groups that are moved or scaled. Otherwise the test page puts the numbers beside the picture.
- Attacks on models appear only so that a learner sees why defences work. No lesson says how to carry one out.

## Next steps, in order

1. Read [the subject guide](../docs/subject-guide.md), [the format](../docs/format.md) and [CONTRIBUTING.md](../CONTRIBUTING.md). They win over everything here.
2. Write the fourth unit, `numbers-all-the-way`, after the pattern of the first three.
3. `finding-a-way-by-search` and `a-network-learns` lend themselves best to pieces that a learner can play with: a maze to search, a small network to train.

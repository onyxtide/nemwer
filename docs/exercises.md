# The ten exercises

Spread them. In every lesson and every checkpoint:

- No type fills more than a quarter of the exercises. Two of a type are always fine, so eight exercises have at most two `choice`, and twelve at most three.
- The same type never comes twice in a row.
- With eight exercises or more there are at least five types, and at least one puzzle with words: `fill`, `order` or `label`.

A learner who doesn't know what comes next stays awake, and an idea that was sorted, moved and put into a sentence stays longer than one that was picked from a list three times. The checks count this for you. `choice` is the easiest to write, so ask of each one whether it could be a puzzle: a list of true and false statements is a `sort`, a chain of causes is an `order`, a definition is a `fill`, and a wrong piece of reasoning is a `spot`.

| Type | Use it when the learner should | Avoid it when |
| --- | --- | --- |
| [`choice`](#choice) | tell a true idea from tempting false ones | the wrong options are silly |
| [`predict`](#predict) | say what a change does, before any calculation | a formula is the only way to know |
| [`number`](#number) | work out a value | the number is only there to be remembered |
| [`formula`](#formula) | express a relation, from basics to expert level | several different formulas would be fair answers |
| [`fill`](#fill) | use new words in a sentence | a synonym would fit the gap as well |
| [`order`](#order) | know the steps of a process, or compare sizes | two items could swap places |
| [`sort`](#sort) | see which group something belongs to | an item fits two groups |
| [`label`](#label) | find the parts of a drawing | the names are printed in the drawing |
| [`spot`](#spot) | find the slip in a proof, or a place in a drawing | there is more than one slip |
| [`explore`](#explore) | move something and discover a relation | the result is known before moving |

There is an eleventh screen in the app, `recall`. You don't write it as an exercise. It is made from the [cards](#recall-cards) of a lesson and only comes up in reviews.

## What makes an exercise good

- **It asks for thinking, not for remembering the sentence above it.** Use a new case, a new number or a new picture.
- **Every wrong answer gets [its own reply](#replies-to-wrong-answers).** "Wrong, try again" is never enough.
- **Each `say`, `right` and `otherwise` gives a reason.** After the answer the learner knows why, also when they guessed. The reply to a wrong answer is read only by those who gave it, so nothing that a later step needs may stand only there.
- **It is fair.** The steps before it, or the lessons before this one, contain everything it needs.
- **It works without seeing, hearing or dragging.** Describe drawings and graphs in `alt`, and places in `find`. Never ask about a colour alone. Write "choose" and "put in order", not "tap", "click" or "drag".
- **It has a second road to its answer.** `check` reaches the answer again in another way, and the checks compare the two.

### Replies to wrong answers

A wrong answer is the moment when somebody wants to know why. Few people read a page of theory, and nearly everybody reads two sentences about their own answer, so this is where much of the theory of a lesson belongs. Write each reply in this order:

1. **Start from their idea.** Say what is right or understandable about it: "I see why, it works like that for a ball." "Half of this is true." "Good thinking, and it would fit if the two were alike."
2. **Turn.** Say what doesn't fit, with the reason: a fact, a number, or what would follow if the answer were right.
3. **Lead on.** End with another way to look at it, a small case to try or a question: "Try to think of it as…" "What would happen with only one of them?" Don't give the answer away, because the learner tries again.

Two or three short sentences are enough. Vary the first words, so that it never sounds like a machine, and never scold or make fun. When you can't think of anything understandable about an option, nobody will choose it, and a better one is missing.

Each type has a place for these replies, and the checks make sure that no wrong answer goes without one:

| Type | What each reply is about | Where you write it |
| --- | --- | --- |
| `choice`, `spot` | the option, line or place that was chosen | its `say` |
| `predict`, `sort` | the item that went the wrong way or into the wrong group | its `say` |
| `number` | a slip and its result, or all numbers `above` or `below` a limit | `wrong`, at least two, and `otherwise` |
| `formula` | a slip and its formula. The app also tries out any other wrong formula and shows a place where it fails | `wrong`, at least two, and `otherwise` |
| `fill` | the gap, or a wrong word in this gap | `wrong` |
| `order` | two neighbours that are the wrong way round | `say` of the later one |
| `label` | the place that got another name | its `say` |
| `explore` | where the controls stand | `wrong`, each with a condition |

After the right answer, `choice`, `spot`, `number` and `formula` offer "Why not the others?", so that somebody who was right at once can read these replies too.

### Hints and mix-ups

`ask` is the task, and `hints` holds one or two hints. Every exercise has both. The first hint points somebody in the right direction, and the second leads closer without giving the answer.

Some wrong answers show that the learner takes one idea for another. Then write `mixes_up` below the `say` of that answer, with the concept that it really belongs to, such as `mixes_up: molar-mass` or `mixes_up: physics/weight`. The profile of a learner shows which two ideas they mix up. This works for a wrong option, line or place, for an entry of `wrong`, and for the items of `predict` and `sort`. Leave it out when the answer is only a slip, such as a forgotten minus.

## choice

One right option, or several with `pick: many`. The options are mixed each time, unless you write `keep_order: true`. A `check` is a statement that is true for right options and false for wrong ones. Options can be pictures too, with `picture: {file, alt}` in place of `text`.

```yaml
exercise:
  type: choice
  ask: Which fraction is the largest?
  hints:
    - Write each one as a decimal number.
  options:
    - text: $\frac{2}{3}$
      correct: true
      check: 2/3 > 3/5
      say: Yes. It is about 0.67, and three fifths is only 0.6.
    - text: $\frac{3}{5}$
      check: 3/5 > 2/3
      say: You may have looked for the largest numbers, and 3 and 5 are. A fraction is about how they compare. As a decimal this one is 0.6. Is one of the others more?
    - text: $\frac{1}{2}$
      check: 1/2 > 3/5
      say: It is true that halves are bigger pieces than thirds and fifths. But here you get only one of them, and more pieces of the others.
```

## predict

Something changes, and each item goes up, down or stays the same. It works well right before an explanation. `check` compares a value before and after the change.

```yaml
exercise:
  type: predict
  ask: What happens to each of these?
  change: A car drives the same road at twice the speed.
  hints:
    - Try it with a road of 100 km, first at 50 km an hour and then at 100.
  items:
    - text: The time for the trip
      goes: down
      check: {before: 100/50, after: 100/100}
      say: The road stays the same, so twice the speed means half the time.
    - text: The energy of its motion
      goes: up
      check: {before: 1^2, after: 2^2}
      say: It grows with the square of the speed, so it is now four times as much.
    - text: The mass of the car
      goes: same
      say: Driving faster doesn't add anything to the car.
```

## number

The learner types a number. `given` holds the values with their units, `check` works the answer out from them, and the units must fit. `tolerance` is a number in the unit of the answer, or a percentage.

Under `wrong`, list at least two slips that people really make, each with the number it leads to. A number there has the same room around it, in proportion to its size. An entry can also hold for all numbers `above` or `below` a limit: a reply such as "more than the whole jug" fits all of them. The exact numbers come first, then the limits in your order, and `otherwise` is for what is left. When a source simply states the number, write `from: <evidence id>` in place of `given` and `check`.

```yaml
exercise:
  type: number
  ask: A jug holds 900 g of water. One mole of water weighs 18.0 g. How many moles are in the jug?
  answer: 50
  unit: mol
  tolerance: 1%
  given: {m: 900 g, M: 18.0 g/mol}
  check: m / M
  right: 900 g is fifty times 18 g, so there are 50 moles.
  wrong:
    - answer: 0.02
      say: The right two numbers, but the other way round. You divided 18 by 900. Ask instead how many times 18 g fits into 900 g.
    - answer: 16200
      say: You multiplied, and that would mean the heavier a mole is, the more moles fit into the jug. Can that be?
    - below: 1
      say: Compare the two weights. The jug holds far more than the 18 g of a single mole, so there must be more than one.
  otherwise: Find out how many times 18 g fits into 900 g.
  hints:
    - How many moles would 36 g be?
```

## formula

The learner types a formula. Any way of writing it counts, so $2(x + 1)$ and $2x + 2$ are the same answer. Give every symbol a meaning and a range. `check` is the same quantity reached in another way: a derivative, an integral, a sum, or an equation that `answer` must satisfy, such as `diff(answer, t) == -k*answer`.

```yaml
exercise:
  type: formula
  ask: What is the derivative of $x^2 \sin x$?
  answer: 2*x*sin(x) + x^2*cos(x)
  symbols:
    x: {means: any number, from: -3, to: 3}
  check: diff(x^2*sin(x), x)
  right: Each factor takes a turn. One is derived while the other waits, and the two results are added.
  wrong:
    - answer: 2*x*cos(x)
      say: Both derivatives are right, and for a sum you would be done. In a product only one factor changes at a time, while the other waits.
    - answer: 2*x*sin(x) - x^2*cos(x)
      say: Nearly there, the product rule is right. The minus belongs to the derivative of the cosine. What does the sine turn into?
  otherwise: Use the product rule. Derive the first factor and keep the second, then the other way round.
  hints:
    - It is a product of two functions.
    - The derivative of $x^2$ is $2x$, and the derivative of $\sin x$ is $\cos x$.
```

Learners can use `+ - * / ^`, brackets, `sqrt`, `cbrt`, `exp`, `ln`, `log10`, `log2`, `sin`, `cos`, `tan`, `asin`, `acos`, `atan`, `sinh`, `cosh`, `tanh`, `abs`, `floor`, `ceil`, `round`, `factorial`, `choose`, `min`, `max`, `pi` and `e`. A `check` can also use `diff`, `integrate`, `limit`, `sum`, `product`, `root`, `det`, `trace`, `rank`, `erf` and `gamma`. [The format](format.md#formulas) shows how they are written.

## fill

The words in double brackets become gaps, and also the tiles to fill them with. Add tempting tiles under `extra`.

Every wrong word in every gap needs a reply under `wrong`. Each reply names its `gap`. With a `tile` it holds for this word in this gap, and without one for every word that has no reply of its own there. One entry for each gap and one for each extra tile are usually enough. A tempting tile may be wrong in one gap for one reason and in the next for another, so give it a reply in each gap where somebody could mean it.

```yaml
exercise:
  type: fill
  ask: Complete the sentences.
  hints:
    - One of the gases is what you breathe out, and another is what you breathe in for.
  text: >-
    In the light, a leaf takes in water and [[carbon dioxide]]. It makes [[sugar]] from them, and gives off
    [[oxygen]].
  extra: [nitrogen, soil]
  right: The sugar feeds the plant, and we breathe the oxygen that is left over.
  wrong:
    - tile: nitrogen
      gap: carbon dioxide
      say: Good thinking, most of the air is nitrogen. But photosynthesis passes it by and uses a much rarer gas.
    - tile: soil
      gap: carbon dioxide
      say: People believed this for centuries, until somebody weighed the pot. The bulk of a plant comes from air and water.
    - gap: carbon dioxide
      say: This gap is for something that goes into the leaf. Which gas do we breathe out, so that a plant can have it?
    - gap: sugar
      say: This one stays in the plant. It is what the plant lives on, so look for something that you could eat.
    - gap: oxygen
      say: This one leaves the leaf. Without plants, we would run out of it.
```

## order

Write the items in the right order. The app mixes them. `ends` names both ends of the scale, and `value` lets the checks compare sizes. Leave `value` out for a process.

Every item but the first needs a `say` with the reason why it comes after the one before it. Learners read it when they have these two the wrong way round, so let it work without the rest.

```yaml
exercise:
  type: order
  ask: Put these in order of size.
  hints:
    - Which of them can get into which?
  ends: {first: Smallest, last: Largest}
  items:
    - {text: A water molecule, value: 3*10^(-10)}
    - text: A flu virus
      value: 10^(-7)
      say: A virus is tiny, but it is still a thing with parts, and those are built from molecules. So a molecule has to be smaller.
    - text: A red blood cell
      value: 8*10^(-6)
      say: Think of how a virus makes us ill. It gets into our cells, so it has to fit inside one.
    - text: A grain of sand
      value: 5*10^(-4)
      say: You can see and feel a grain of sand. Has anybody ever seen a single blood cell without a microscope?
  right: Each step is at least fifty times larger than the one before.
```

## sort

Two to four groups, two to eight items in total. Every item says why it belongs there.

```yaml
exercise:
  type: sort
  ask: Which of these are fish?
  hints:
    - What an animal looks like can mislead. Ask how it breathes, and whether it has a skeleton.
  groups:
    - name: Fish
      items:
        - {text: Seahorse, say: "It doesn't look like one, but it breathes with gills and swims with fins."}
        - {text: Shark, say: "A shark is a fish with a skeleton of cartilage."}
    - name: Not fish
      items:
        - {text: Dolphin, say: "It breathes air and feeds its calves with milk, so it is a mammal."}
        - {text: Octopus, say: "It has gills but no bones at all. Snails are closer relatives than fish."}
```

## label

Numbers appear on parts of a drawing, and the learner gives each a name. `part` is the `id` of that part in the SVG file. `find` tells somebody who can't see the drawing which part is meant, without saying its name. The names must not be printed in the drawing. `say` is the reply to somebody who gave this place another name. It tells what there is to notice about it, without its name.

```yaml
exercise:
  type: label
  ask: Name the parts of the plant.
  hints:
    - Start with the part that is under the ground.
  figure:
    file: figures/plant.svg
    alt: A whole plant, with one part under the ground and three above it.
  places:
    - part: roots
      name: Roots
      find: The thin branching lines under the ground
      say: This part never sees the light. It holds the plant in the ground and drinks for it.
    - part: stem
      name: Stem
      find: The long upright part that carries everything else
      say: Everything else hangs on this part. Think of it as a pipe and a pole in one.
    - part: leaf
      name: Leaf
      find: The flat green part that grows out at the side
      say: Flat and green is a good shape for catching light. Which part of a plant lives on that?
    - part: flower
      name: Flower
      find: The round part at the very top
      say: This part has a colour of its own, so that insects find it. The green parts don't need to be found.
  extra: [Seed]
  right: Water comes in at the roots and travels up the stem to the leaf and the flower.
```

```svg
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 350 280">
  <rect y="190" width="350" height="90" fill="var(--nw-wash, #E3EEFA)"/>
  <path d="M0 190H350" stroke="var(--nw-ink-soft, #4A5872)" stroke-width="3"/>
  <g fill="none" stroke-width="6" stroke-linecap="round">
    <path id="roots" d="M175 190V250M175 205L130 245M175 215L222 252" stroke="var(--nw-gold, #E0A02C)"/>
    <path id="stem" d="M175 190V80" stroke="var(--nw-leaf, #0F8A73)"/>
  </g>
  <path id="leaf" d="M175 150Q205 95 265 105Q240 155 175 150Z" fill="var(--nw-leaf, #0F8A73)"/>
  <g id="flower" stroke="var(--nw-ink, #0B1730)" stroke-width="3">
    <circle cx="175" cy="55" r="32" fill="var(--nw-violet, #7656C9)"/>
    <circle cx="175" cy="55" r="12" fill="var(--nw-gold, #E0A02C)"/>
  </g>
</svg>
```

## spot

One line is wrong, and the learner finds it. For a line that can be checked, `check` holds its statement. It must be false for the line to find and true for the others. For a drawing, use `figure` with `places`, each with `part`, `find`, `say` and one `correct: true`.

```yaml
exercise:
  type: spot
  ask: Somebody solves an equation. Choose the line where it goes wrong.
  hints:
    - Ask of each line whether it follows from the one before.
  lines:
    - text: We want $x$ from $2(x + 3) = 10$.
      say: This is only the question. The slip comes later.
    - text: So $2x + 3 = 10$.
      correct: true
      check: 2*(x + 3) == 2*x + 3
      say: Yes. The 2 multiplies everything in the brackets, so it should be $2x + 6 = 10$.
    - text: Take away 3, and $2x = 7$.
      check: 10 - 3 == 7
      say: This follows from the line before it. The slip came earlier.
    - text: Halve both sides, and $x = 3.5$.
      check: 7/2 == 3.5
      say: This step is fine. It only carries an earlier slip along.
```

## explore

The learner moves one to three controls and watches a graph and up to four numbers until they reach a goal. `values` are worked out from the controls, in this order. Name one `solution`. The checks make sure that it works, that the start doesn't already meet the goal, and that guessing doesn't pay.

Under `wrong`, answer at least two kinds of wrong place, such as too little and too much. `when` is a condition with the controls and values, and the first one that holds is shown. Together they have to cover every place where somebody can stop.

```yaml
exercise:
  type: explore
  ask: You throw a ball at 10 metres per second. Which angle takes it furthest?
  hints:
    - Try a flat throw and a steep one first.
  controls:
    - {id: angle, label: Angle of the throw, unit: °, from: 10, to: 80, step: 5, start: 20}
  values:
    a: angle*pi/180
    reach: 10^2*sin(2*a)/9.8
  graph:
    alt: The path of the ball, a curve that rises and comes down again. Its shape changes with the angle.
    x: {label: Distance in metres, from: 0, to: 12}
    y: {label: Height in metres, from: 0, to: 6}
    curves:
      - {label: Path, y: x*tan(a) - 9.8*x^2/(2*(10*cos(a))^2), colour: blue}
    points:
      - {x: reach, y: 0}
  readouts:
    - {label: Distance, value: reach, unit: m}
  goal: reach > 10.2
  solution: {angle: 45}
  right: A flat throw lands too soon and a steep one goes nowhere. Halfway between them is best.
  wrong:
    - when: angle < 45
      say: A flat throw is fast along the ground, that part is right. But the ball lands before it can use its speed. Give it more time in the air.
    - when: angle > 45
      say: Now the ball stays up for long, but most of its speed goes into climbing. Watch the distance while you lower the angle a little.
```

## Recall cards

Three to eight cards per lesson, each about one concept. The app asks them again days and weeks later, just before the learner would forget. Ask for one idea, and keep the answer short enough to compare in your head.

```yaml
cards:
  - id: what-roots-do
    concept: water-in-plants
    ask: Through which part does water enter a plant?
    answer: Through its roots.[@roots]
```

# Handoff: robotics

State on 27 December 2026. The map is complete, and the first unit has its lessons. The subject's sign is an arm that has picked something up.

## What is there

40 units with 219 concepts, 172 lessons and 40 checkpoints, each unit with an animal of its own.

| Level | Units |
| --- | --- |
| Foundations | `what-makes-a-robot`, `robots-that-react`, `counting-wheel-turns`, `robot-senses`, `arms-and-joints`, `picking-things-up`, `finding-a-way`, `robots-without-bones`, `many-small-robots`, `robots-and-people` |
| Core | `frames-and-poses`, `where-is-the-hand`, `smooth-motion`, `driving`, `flying`, `searching-the-map`, `space-of-all-positions`, `where-am-i`, `making-maps`, `robot-decisions`, `robot-sight` |
| Advanced | `speeds-and-forces-of-an-arm`, `gentle-touch`, `random-roads`, `map-and-place-together`, `mixing-senses`, `how-to-hold`, `walking`, `soft-bodies`, `robots-for-the-body`, `teams`, `robots-on-the-road`, `learning-robots`, `from-simulation-to-reality`, `under-water-and-in-space`, `tiny-robots`, `people-and-robots` |
| Expert | `best-possible-motion`, `turning-without-a-tangle`, `robots-that-follow-words` |

- [robotics/places.md](robotics/places.md) names, for every idea, the source and the place that was read. Start there when you write a lesson.
- `curriculum/robotics/review.yaml` keeps what the independent readers wrote. Their small remarks often name what a lesson should add.

## The lessons so far

`what-makes-a-robot` has its four lessons and its checkpoint: `robot-or-not`, `look-choose-move`, `who-is-in-charge`, `on-land-in-water-in-the-air` and `what-makes-a-robot-checkpoint`.

- **Pip** leads through the unit, a small round robot with two big eyes. The model is `assets/models/little-robot`, with parts that the app can point at: sensors, computer, motors, wheels, battery, wires and lid. It has one animation, `look-around`.
- [robotics/little_robot.py](robotics/little_robot.py) builds the model in Blender. It needs the helpers next to the other figures, so copy it into `design/3d/figures/` to run it.
- Robat, the robot that hears like a bat, comes from `yovel-robat`. It returns well in `robot-senses`.
- The four explore pieces are the ball that rolls in, the rover on the Moon, the bolted arm and the weeding machine. Three of them are about the same idea, how far a robot moves blind. `robots-that-react` can build on it.

## Where the sources come from

Mario decided on 27 December 2026: papers come only from his audited list, and the catalogued open textbooks and courses can still teach the basics. So every paper on this map is on that list. Four open works carry the basics: *Elements of Robotics* by Ben-Ari and Mondada, *Robotic Systems* by Hauser, PythonRobotics by Sakai, and the documentation of ROS 2. *Engineering Statics* by Baker and Haynes teaches when a body slides or tips, and the lecture notes by Asada and Leonard teach the peg in the hole.

- These papers are on [the subject's page](../sources/subjects/robotics.md) but not on Mario's list, so the map doesn't use them: the classics by Brooks, Denavit and Hartenberg, Durrant-Whyte and Bailey, Hart, Nilsson and Raphael, Kalman, Kavraki, Khatib, LaValle, Raibert, Rubenstein and Thrun, and the newer ones by Cadena, Hegde, Haviland, Krawciw, Mascaro, Orthey, Tang, Torras and Yasa.
- Two books that can't be adapted (Correll, Herath) and four with all rights reserved (LaValle, Lynch and Park, Dellaert and Kaess, Tedrake) aren't named either.
- Never put `veness-controls-engineering-frc` (CC BY-SA) into one lesson with `asada-introduction-robotics`, `baker-engineering-statics`, `bullo-robotic-planning-kinematics`, `sola-quaternion-kinematics`, `sola-micro-lie-theory` or `capuano-robot-learning-tutorial` (NonCommercial). No idea on the map mixes them.
- Some papers were read only as abstracts, and [places.md](robotics/places.md) says so for each idea. Four of them wait for Springer Nature's sites, which are down until 3 January 2027: `jarraya-satnav-denied`, `kleeberger-learning-grasping`, `campagna-trust-robots` and `hoffman-human-intent`. Read them in full before a lesson leans on them.

## Borders

- **Engineering** teaches sensors, actuators, feedback, PID, state space, the Kalman filter, model-predictive control, calibration, degrees of freedom, satellite and inertial navigation. This map links to those ids.
- The units on arms, finding a way and soft robots that engineering had planned are here now. Their ids live on, as ids or as aliases: `robot-kinematics`, `robot-jacobian`, `inverse-kinematics`, `trajectory-planning`, `force-control`, `a-star-search`, `obstacle-avoidance`, `configuration-space`, `sampling-based-planning`, `swarm-robotics`, `soft-actuator`, `soft-sensing`, `morphological-computation`, `learning-based-control`, `untethered-robot`, `dead-reckoning`, `sensor-fusion`, `simultaneous-localisation-and-mapping`.
- **Computer science** links to `a-star-search`, `search-heuristic`, `grid-map`, `grid-search`, `robot-states`, `behaviour-tree`, `robot-messages` and `real-time-deadline`. Don't rename them.
- **AI and machine learning** teaches neural networks, reinforcement learning, transformers and diffusion models in general. Here they only move a robot.
- **Biophysics** teaches how animals walk, fly and swim, and `scallop-theorem`, which `helical-microswimmer` needs.
- No lesson is about weapons.

Many links lead to maps that aren't merged yet. `nemwer check` calls them `map/waiting`. Look at them again when those maps arrive.

## Ideas that still need a source

The readers or the textbooks name them, but nothing on Mario's list or in the open textbooks teaches them well enough:

- the zero-moment point, running and hopping, for `walking`. The map has only `static-balance`, standing with the weight above the feet, and the caught falls of slow walking.
- the friction cone, for `how-to-hold`. *Engineering Statics* §9.1 has the friction angle, which is the flat version of it.
- things that roll, throwing and catching, for `how-to-hold`. The map has pushing, the peg in the hole and turning a thing in the hand.
- finding where a known thing lies and how it is turned, from a picture, before `known-and-unknown-objects`. The map of AI and machine learning may teach it one day.
- several robots, or a robot and moving obstacles, that plan ways which cross
- a robot that is carried somewhere else without noticing (the kidnapped robot), for `where-am-i`
- how much harm one wrong match does to a map, for `data-association`
- planning with speed and force limits from the start (kinodynamic planning), for `random-roads`
- screw axes and twists
- which of two simple rules wins when they disagree (Brooks's layers), for `robots-that-react`
- robots that take themselves apart and rebuild themselves, two arms that carry one thing, and feeling through a remote hand (haptics)

One thought for a later change: `mixing-senses` could stand before `map-and-place-together`. Then `landmark-slam` could name `extended-kalman-filter` as a need. A reader checked that no need breaks, but the map has to be read again as a whole after such a move.

## Sources that programs can't open

`sorensen-localization-problem-underwater` is on Mario's list and open to all, but the publisher's site and the university's refuse programs. Somebody has to open it in a browser before `underwater-localisation` gets its lesson. Only its abstract was read.

## Next steps, in order

1. Read [the subject guide](../docs/subject-guide.md), [the format](../docs/format.md) and [CONTRIBUTING.md](../CONTRIBUTING.md). They win over everything here.
2. Write the next unit, `robots-that-react`, after the pattern of `what-makes-a-robot`. It and `finding-a-way` lend themselves best to pieces that a learner can play with: a little car with wires, a line to follow, a wave that fills a maze.
3. Build models of the animals in the glass style of the others.
4. After 3 January 2027, read in full what was read only as an abstract.

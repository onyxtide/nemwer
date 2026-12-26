# Handoff: robotics

State on 26 December 2026. The subject is new. It has its entry in [`curriculum/subjects.yaml`](../curriculum/subjects.yaml) and its sign, an arm that has picked something up. There is no map yet.

## What it teaches

How an arm reaches a point, how a robot plans a way (with A*), how it finds out where it is and draws the map at the same time, walking and gripping, soft robots and swarms.

**From engineering**, whose map isn't merged, come the planned units `robot-arms`, `finding-a-way` and `soft-robots`, and dead reckoning, sensor fusion and SLAM.

**Leave to others:** sensors, actuators, feedback, PID, state space, the Kalman filter and model-predictive control (engineering, which promised some of them to space science), graphs, matrices and rotations (mathematics), algorithms in general (computer science), neural networks and reinforcement learning in general (AI and machine learning), how animals move (biophysics and zoology).

## What to watch

- This subject leans on engineering, computer science and AI. Its map comes best after theirs, or beside them.
- Mario wants the expert level to rest on work that lasts, such as the papers on the Kalman filter, on robots that react without a plan, and on robots that reckon with chance. The newest demonstrations of companies aren't sources.
- No lesson is about weapons.

## Next steps, in order

1. **Start from the sources.** They were catalogued on 26 December 2026, each with its licence. [The subject's page](../sources/subjects/robotics.md) names books and courses to begin with, work packages, the gaps, and what to watch out for. Read a paper itself, and its licence, before you build on it.
2. Read [the subject guide](../docs/subject-guide.md), [the format](../docs/format.md) and [CONTRIBUTING.md](../CONTRIBUTING.md). They win over everything here.
3. List the concepts for all four levels, starting from the contents of two or three of the best books in the catalogue. Search with `uv run nemwer find` before you add one.
4. Group them into units, each with an animal that no other subject has. [animals.md](animals.md) lists those that are taken.
5. Write `curriculum/robotics/map.yaml` with `complete: true` and one file for each unit. Run `uv run nemwer check robotics`.
6. Give the map to an independent reader, record the form, repair, and open a pull request with the map alone.
7. Write the lessons unit by unit, after the pattern of `first-look` in quantum mechanics.

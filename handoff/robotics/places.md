# Where each idea of robotics is in its source

For whoever writes a lesson: the place that was read when the map was made. Open it again before you write, because the summaries are in our own words. A name in brackets behind a chapter is a heading of the page.


## `what-makes-a-robot`: What makes a robot

| Idea | Sources | Place |
| --- | --- | --- |
| `robot` | `hauser-robotic-systems`, `sakai-pythonrobotics` | Hauser, What is Robotics, "necessary conditions"; PythonRobotics, Definition of Robotics |
| `robot-parts` | `sakai-pythonrobotics`, `ben-ari-elements-of-robotics` | PythonRobotics, Definition of Robotics, Key components; Ben-Ari §1.6 |
| `sense-decide-act` | `ben-ari-elements-of-robotics` | Ben-Ari §3 and §1.7 (the algorithms run whenever a sensor event or timer fires) |
| `robot-autonomy` | `ben-ari-elements-of-robotics`, `hauser-robotic-systems` | Ben-Ari §1.3 (autopilot of a drone); Hauser, What is Robotics (the remote-controlled drone and the surgical robot, robots or not?) |
| `kinds-of-robots` | `ben-ari-elements-of-robotics` | Ben-Ari §1.1 and Fig. 1.1 |

## `robots-that-react`: Robots that react

| Idea | Sources | Place |
| --- | --- | --- |
| `reactive-behaviour` | `ben-ari-elements-of-robotics` | Ben-Ari ch. 3, opening |
| `braitenberg-vehicle` | `ben-ari-elements-of-robotics` | Ben-Ari §3.1 and activities in ch. 3 |
| `line-following` | `ben-ari-elements-of-robotics` | Ben-Ari §3.4 |
| `robot-states` | `ben-ari-elements-of-robotics`, `sakai-pythonrobotics` | Ben-Ari §4.1–4.3; PythonRobotics, State Machine, Core Concepts |

## `counting-wheel-turns`: Counting wheel turns

| Idea | Sources | Place |
| --- | --- | --- |
| `wheel-encoder` | `ben-ari-elements-of-robotics`, `sakai-pythonrobotics` | Ben-Ari §5.8; PythonRobotics, Internal Sensors |
| `differential-drive` | `ben-ari-elements-of-robotics` | Ben-Ari §1.6.1 and §5.5 |
| `dead-reckoning` | `ben-ari-elements-of-robotics` | Ben-Ari §5.4 and §5.6 |
| `odometry-drift` | `ben-ari-elements-of-robotics` | Ben-Ari §5.7 |

## `robot-senses`: Eyes and ears of a robot

| Idea | Sources | Place |
| --- | --- | --- |
| `inner-and-outer-senses` | `ben-ari-elements-of-robotics`, `sakai-pythonrobotics` | Ben-Ari §2.1; PythonRobotics, Internal and External Sensors |
| `active-sensor` | `ben-ari-elements-of-robotics`, `yovel-robat` | Ben-Ari §2.1 and Fig. 2.1 (exteroceptive sensors are active or passive); Yovel and Eliakim on the Robat |
| `distance-sensing` | `ben-ari-elements-of-robotics`, `yovel-robat` | Ben-Ari §2.2 and §2.2.1; Yovel and Eliakim on the Robat |
| `lidar` | `ben-ari-elements-of-robotics`, `yeong-sensor-sensor-fusion-technology` | Ben-Ari §2.2.5; Yeong et al., section on LiDAR |
| `robot-camera` | `ben-ari-elements-of-robotics` | Ben-Ari §2.3 and §12.1 |
| `sensor-range` | `ben-ari-elements-of-robotics` | Ben-Ari §2.5 (range and resolution) |
| `trusting-a-sensor` | `ben-ari-elements-of-robotics` | Ben-Ari §2.5 (precision and accuracy) |

## `arms-and-joints`: Arms and joints

| Idea | Sources | Place |
| --- | --- | --- |
| `robot-joint` | `hauser-robotic-systems`, `ben-ari-elements-of-robotics` | Hauser, Kinematics, Robot configuration; Ben-Ari ch. 16 |
| `end-effector` | `ben-ari-elements-of-robotics`, `hauser-robotic-systems` | Ben-Ari §1.6 and ch. 16; Hauser, Kinematics |
| `workspace` | `ben-ari-elements-of-robotics`, `hauser-robotic-systems` | Ben-Ari §16.2 (the ring); Hauser, Kinematics, Reachable workspace |
| `industrial-robot` | `ben-ari-elements-of-robotics` | Ben-Ari §1.1 and §1.2 |

## `picking-things-up`: Picking things up

| Idea | Sources | Place |
| --- | --- | --- |
| `gripper` | `terrile-robotic-hands` | Terrile et al., Soft Grippers, first paragraphs |
| `soft-gripper` | `terrile-robotic-hands` | Terrile et al., on PneuNets and the fin ray gripper of 1997 |
| `suction-cup` | `liu-switchable-adhesion`, `cao-soft-robots-ai` | Liu and Yan, the passages on octopus suckers (pressure difference) and on the magnetic suction cup; Cao et al., on suckers that need a tight seal |
| `robot-touch` | `cao-soft-robots-ai` | Fig. 5 and the section on tactile perception |
| `switchable-grip` | `liu-switchable-adhesion` | Introduction and the sections on each trigger |

## `finding-a-way`: Finding a way

| Idea | Sources | Place |
| --- | --- | --- |
| `obstacle-avoidance` | `ben-ari-elements-of-robotics` | Ben-Ari §7.1 |
| `wall-following` | `ben-ari-elements-of-robotics` | Ben-Ari §7.1.1–7.1.3 (conditional wall following, Pledge) |
| `bug-algorithm` | `hauser-robotic-systems`, `sakai-pythonrobotics` | Hauser, Geometric Motion Planning, Bug algorithms (what the robot must know; the simple rule and the one that remembers); PythonRobotics, Bug planner |
| `grid-map` | `ben-ari-elements-of-robotics` | Ben-Ari §9.1–9.2 |
| `grid-search` | `ben-ari-elements-of-robotics`, `sakai-pythonrobotics` | Ben-Ari §10.1 and §10.1.1; PythonRobotics, Breadth First Search |

## `robots-without-bones`: Robots without bones

| Idea | Sources | Place |
| --- | --- | --- |
| `soft-robot` | `liow-jellyphant`, `terrile-robotic-hands` | Liow et al., What are Soft Robots?; Terrile et al. |
| `air-muscle` | `terrile-robotic-hands` | Terrile et al., on pneumatic networks (PneuNets) |
| `jamming` | `liow-jellyphant`, `terrile-robotic-hands` | Liow et al., on jamming; Terrile et al., on the jamming gripper |
| `growing-robot` | `mcfarland-robots-grow-like-vines` | McFarland et al., on vine robots |
| `bio-inspired-robot` | `mcfarland-robots-grow-like-vines`, `li-deep-sea-soft-robots` | McFarland et al., How Do Plants Grow?; Li et al., Fig. 1–2 |

## `many-small-robots`: Many small robots

| Idea | Sources | Place |
| --- | --- | --- |
| `swarm-robotics` | `ben-ari-elements-of-robotics`, `schranz-swarm-robotic-behaviors-applications` | Ben-Ari §15 and §15.1; Schranz et al., introduction |
| `local-interaction` | `duan-animal-collective-behaviors-swarm`, `schranz-swarm-robotic-behaviors-applications` | Duan et al., abstract and first sections; Schranz et al. §2.1 |
| `stigmergy` | `ben-ari-elements-of-robotics` | Ben-Ari §7.3–7.5 and §15.2 |
| `collective-pushing` | `ben-ari-elements-of-robotics`, `schranz-swarm-robotic-behaviors-applications` | Ben-Ari §15.3.3 (occlusion-based collective pushing); Schranz et al. §2.1.2, collective transport |
| `swarm-robustness` | `ben-ari-elements-of-robotics`, `schranz-swarm-robotic-behaviors-applications` | Ben-Ari ch. 15, opening (one robot out of ten); Schranz et al., on robustness |
| `swarm-scalability` | `ben-ari-elements-of-robotics`, `schranz-swarm-robotic-behaviors-applications` | Ben-Ari ch. 15, opening (flexible and scalable); Schranz et al., on scalability |

## `robots-and-people`: Robots among people

| Idea | Sources | Place |
| --- | --- | --- |
| `service-robot` | `ben-ari-elements-of-robotics`, `cagiltay-what-can-robots-do` | Ben-Ari §1.1; Cagiltay et al. |
| `robot-safety` | `ben-ari-elements-of-robotics`, `zhao-elderly-care-robots` | Ben-Ari §1.2; Zhao et al. §3, Safe interaction methods (speed limits, safety zones, distance) |
| `social-robot` | `henschel-social-robots`, `cagiltay-what-can-robots-do` | Henschel et al., abstract and introduction |
| `robot-responsibility` | `bartneck-ethics-robotics-ai` | Bartneck et al., ch. 5, §5.2.1 (a system that can’t feel can’t be punished) and §5.4 (many hands), read in the copy on the authors’ page |

## `frames-and-poses`: Frames and poses

| Idea | Sources | Place |
| --- | --- | --- |
| `coordinate-frame` | `hauser-robotic-systems`, `ben-ari-elements-of-robotics` | Hauser, Coordinate Transformations; Ben-Ari §16.4 |
| `robot-pose` | `hauser-robotic-systems`, `ben-ari-elements-of-robotics` | Hauser, Coordinate Transformations; Ben-Ari §5.4 and §5.10 |
| `rigid-transform` | `hauser-robotic-systems`, `ben-ari-elements-of-robotics` | Hauser, Coordinate Transformations, Rigid transforms; Ben-Ari §16.3–16.4 |
| `homogeneous-transform` | `hauser-robotic-systems` | Hauser, Coordinate Transformations, Homogeneous coordinates |
| `frame-tree` | `ros-2-documentation` | ROS 2 documentation, About tf2 and Introducing tf2 |
| `euler-angles` | `hauser-robotic-systems`, `ben-ari-elements-of-robotics` | Hauser, 3D Rotations, Euler angles; Ben-Ari §16.5.4–16.5.5 |

## `where-is-the-hand`: Where is the hand?

| Idea | Sources | Place |
| --- | --- | --- |
| `forward-kinematics` | `hauser-robotic-systems`, `ben-ari-elements-of-robotics` | Hauser, Kinematics, Forward kinematics; Ben-Ari §16.1 |
| `link-parameters` | `hauser-robotic-systems` | Hauser, Kinematics, conventions (Denavit–Hartenberg) and URDF |
| `inverse-kinematics` | `ben-ari-elements-of-robotics`, `hauser-robotic-systems` | Ben-Ari §16.2; Hauser, Inverse Kinematics, Analytical IK in 2D |
| `several-arm-solutions` | `hauser-robotic-systems` | Hauser, Inverse Kinematics, number of solutions |
| `parallel-robot` | `hauser-robotic-systems` | Hauser, Kinematics, serial, branched and parallel mechanisms, and Configurations for parallel mechanisms (each joint affects the others) |
| `kinematic-calibration` | `hauser-robotic-systems` | Hauser, Calibration, Overview and Identifiability |

## `smooth-motion`: Smooth motion

| Idea | Sources | Place |
| --- | --- | --- |
| `trajectory-planning` | `hauser-robotic-systems`, `sakai-pythonrobotics` | Hauser, Robot Control, reference trajectories; PythonRobotics, Quintic polynomials planning |
| `velocity-profile` | `hauser-robotic-systems` | Hauser, Robot Control, Go-To command and velocity-limited and acceleration-limited motion |
| `polynomial-trajectory` | `sakai-pythonrobotics`, `hauser-robotic-systems` | PythonRobotics, Quintic polynomials planning (equations for position, velocity and acceleration at both ends) |
| `motion-queue` | `hauser-robotic-systems` | Hauser, Robot Control, Motion queues |

## `driving`: Driving

| Idea | Sources | Place |
| --- | --- | --- |
| `nonholonomic-constraint` | `ben-ari-elements-of-robotics`, `sakai-pythonrobotics` | Ben-Ari §5.10–5.12; PythonRobotics, Move to a Pose Control |
| `steering-model` | `sakai-pythonrobotics` | PythonRobotics, Steering Motion Model |
| `path-tracking` | `sakai-pythonrobotics` | PythonRobotics, Path Tracking (what it is) and Pure pursuit tracking (the target point) |
| `dubins-path` | `sakai-pythonrobotics` | PythonRobotics, Dubins path planning and Reeds Shepp planning |
| `omnidirectional-drive` | `ben-ari-elements-of-robotics` | Ben-Ari §5.12 (Swedish wheel, omnidirectional robot) |

## `flying`: Flying

| Idea | Sources | Place |
| --- | --- | --- |
| `quadrotor` | `idrissi-quadrotor-review` | Idrissi et al. §4, pairs of motors turning clockwise and counter-clockwise, hovering, Fig. 5 (author copy at open-access.bcu.ac.uk/12591) |
| `thrust-mixing` | `idrissi-quadrotor-review` | Idrissi et al. §4, Table 3 and Figs 5–6 (pitch, roll and yaw from motor speeds) |
| `underactuated-robot` | `idrissi-quadrotor-review` | Idrissi et al. §5.2 (under-actuated; sideways motion through a tilt) |
| `cascaded-control` | `veness-controls-engineering-frc`, `idrissi-quadrotor-review` | Veness §8.8 (outer layer consumes a pose command, inner layer a velocity command); Idrissi et al. §6 (three inner loops for the attitude, a separate position controller) |

## `searching-the-map`: Searching the map

| Idea | Sources | Place |
| --- | --- | --- |
| `search-heuristic` | `ben-ari-elements-of-robotics`, `hauser-robotic-systems` | Ben-Ari §10.3 (steps to the goal without obstacles); Hauser, Geometric Motion Planning, grid search |
| `a-star-search` | `ben-ari-elements-of-robotics`, `sakai-pythonrobotics` | Ben-Ari §10.3; PythonRobotics, Grid based search, A* algorithm |
| `obstacle-inflation` | `hauser-robotic-systems` | Hauser, Geometric Motion Planning, Planar translating disks and Fig. 11 (obstacles fattened by the radius) |
| `visibility-graph` | `hauser-robotic-systems`, `sakai-pythonrobotics` | Hauser, Geometric Motion Planning, Visibility graph |
| `cell-decomposition` | `hauser-robotic-systems` | Hauser, Geometric Motion Planning, Cell decomposition |
| `potential-field` | `sanchez-ibanez-path-planning-autonomous-mobile`, `hauser-robotic-systems` | Sánchez-Ibáñez et al. §3, Artificial Potential Fields; Hauser, Motion Planning in Higher Dimensions, Potential fields |

## `space-of-all-positions`: The space of all positions

| Idea | Sources | Place |
| --- | --- | --- |
| `configuration-space` | `hauser-robotic-systems`, `ben-ari-elements-of-robotics` | Hauser, Kinematics, Configuration; Geometric Motion Planning, configuration space |
| `space-that-wraps-around` | `bullo-robotic-planning-kinematics` | Bullo and Smith §3 (the 2-torus as product of two circles, Fig. 3.12) |
| `configuration-obstacle` | `hauser-robotic-systems` | Hauser, Geometric Motion Planning, C-obstacles |
| `collision-detection` | `hauser-robotic-systems` | Hauser, Motion Planning in Higher Dimensions, feasibility queries and dynamic collision checking |

## `where-am-i`: Where am I?

| Idea | Sources | Place |
| --- | --- | --- |
| `landmark-localisation` | `ben-ari-elements-of-robotics` | Ben-Ari §8.1–8.2 |
| `probabilistic-localisation` | `ben-ari-elements-of-robotics`, `sakai-pythonrobotics` | Ben-Ari §8.4; PythonRobotics, Histogram filter localization, steps 1–4 |
| `motion-uncertainty` | `ben-ari-elements-of-robotics`, `sakai-pythonrobotics` | Ben-Ari §8.5; PythonRobotics, Histogram filter localization, step 2 |
| `bayes-filter` | `sakai-pythonrobotics`, `ben-ari-elements-of-robotics` | PythonRobotics, Localization and Histogram filter (prediction and update steps); Ben-Ari §8.4–8.5 |
| `particle-filter` | `sakai-pythonrobotics` | PythonRobotics, Particle filter localization |
| `data-association` | `sakai-pythonrobotics` | PythonRobotics, EKF SLAM, 2 - Update (each observation is matched to the nearest known landmark, measured against the doubt; too far from all of them means a new one) |

## `making-maps`: Making maps

| Idea | Sources | Place |
| --- | --- | --- |
| `kinds-of-robot-maps` | `al-tawil-visual-slam-robotics`, `ben-ari-elements-of-robotics` | Al-Tawil et al. §2.3 (topological, volumetric, feature-based maps); Ben-Ari §9.1 |
| `occupancy-grid` | `ben-ari-elements-of-robotics`, `sakai-pythonrobotics` | Ben-Ari §9.3.1; PythonRobotics, Lidar to grid map |
| `frontier-exploration` | `ben-ari-elements-of-robotics` | Ben-Ari §9.3–9.4 |
| `coverage-path` | `sakai-pythonrobotics` | PythonRobotics, Coverage path planner (grid-based sweep, spiral spanning tree, wavefront) |

## `robot-decisions`: Deciding in time

| Idea | Sources | Place |
| --- | --- | --- |
| `behaviour-tree` | `iovino-behavior-trees`, `sakai-pythonrobotics` | PythonRobotics, Behavior Tree (sequence, selector, decorators); Iovino et al., the section on how the tree works (Sequence, Fallback, ticks), read in the authors' copy at arXiv, 2005.05842 |
| `planning-layers` | `sanchez-ibanez-path-planning-autonomous-mobile`, `sakai-pythonrobotics`, `ben-ari-elements-of-robotics` | Sánchez-Ibáñez et al. §1–3 (global and local planners, dynamic window approach); Ben-Ari §10.4 and Fig. 10.13 (planning above, avoiding below) |
| `robot-messages` | `ros-2-documentation` | ROS 2 tutorials, Understanding nodes and Understanding topics |
| `real-time-deadline` | `ros-2-documentation` | ROS 2 documentation, Real-time programming, Background (deadlines, jitter, inverted pendulum) |

## `robot-sight`: How robots see

| Idea | Sources | Place |
| --- | --- | --- |
| `pinhole-camera-model` | `yeong-sensor-sensor-fusion-technology` | Yeong et al. §3.1.1, camera matrix and the ideal pinhole camera |
| `camera-calibration` | `yeong-sensor-sensor-fusion-technology`, `hauser-robotic-systems` | Yeong et al. §3.1.1, Intrinsic Calibration; Hauser, Calibration |
| `edge-detection` | `ben-ari-elements-of-robotics` | Ben-Ari §12.4 |
| `visual-features` | `ben-ari-elements-of-robotics`, `al-tawil-visual-slam-robotics` | Ben-Ari §12.5 (corners); Al-Tawil et al. §2 (feature points between frames) |
| `stereo-vision` | `yeong-sensor-sensor-fusion-technology` | Yeong et al. §2.1, stereo cameras, baseline and disparity |

## `speeds-and-forces-of-an-arm`: Speeds and forces of an arm

| Idea | Sources | Place |
| --- | --- | --- |
| `robot-jacobian` | `hauser-robotic-systems` | Hauser, Inverse Kinematics, Jacobian; Robot Dynamics |
| `singular-configuration` | `hauser-robotic-systems` | Hauser, Inverse Kinematics, Singularities and the rank of the Jacobian |
| `manipulability` | `hauser-robotic-systems` | Hauser, Inverse Kinematics, Manipulability |
| `joint-torques-from-force` | `hauser-robotic-systems` | Hauser, Robot Dynamics and Robot Control (torques as the transposed Jacobian times the force) |
| `redundant-arm` | `hauser-robotic-systems` | Hauser, Inverse Kinematics, Redundancy, self-motion manifold and null space |
| `mobile-manipulation` | `capuano-robot-learning-tutorial` | Capuano et al. §2.2, Different Types of Motion (manipulation and locomotion combined, with a much larger set of control variables) |
| `numerical-inverse-kinematics` | `hauser-robotic-systems` | Hauser, Inverse Kinematics, Numerical IK, local minima and random restarts |
| `visual-servoing` | `moveit-documentation`, `papadopoulos-capture-space` | MoveIt, Realtime Servo (commands as velocities or a pose of the end effector, for visual servoing); Papadopoulos et al., Visual Servoing (a tumbling target followed with camera and filter) |

## `gentle-touch`: A gentle touch

| Idea | Sources | Place |
| --- | --- | --- |
| `arm-dynamics` | `hauser-robotic-systems` | Hauser, Robot Dynamics, Lagrangian and the dynamics equation |
| `effective-inertia` | `hauser-robotic-systems` | Hauser, Robot Dynamics, Effective inertia |
| `gravity-compensation` | `hauser-robotic-systems`, `baud-control-strategies-lower-limb` | Hauser, Robot Control, Gravity compensation; Baud et al., model-based gravity compensation |
| `computed-torque-control` | `hauser-robotic-systems` | Hauser, Robot Control, Feedforward torques and Computed torque control |
| `force-control` | `hauser-robotic-systems`, `papadopoulos-capture-space` | Hauser, Robot Control, Force and impedance control |
| `impedance-control` | `hauser-robotic-systems`, `baud-control-strategies-lower-limb` | Hauser, Robot Control, Force and impedance control; Baud et al., low-level control |
| `operational-space-control` | `hauser-robotic-systems` | Hauser, Robot Control, Operational space control |

## `random-roads`: Random roads

| Idea | Sources | Place |
| --- | --- | --- |
| `planning-in-many-dimensions` | `hauser-robotic-systems` | Hauser, Motion Planning in Higher Dimensions, the curse of dimensionality |
| `sampling-based-planning` | `hauser-robotic-systems` | Hauser, Motion Planning in Higher Dimensions, Sampling-based motion planning |
| `probabilistic-roadmap` | `hauser-robotic-systems`, `sakai-pythonrobotics` | Hauser, Motion Planning in Higher Dimensions, PRM; PythonRobotics, Probabilistic Road-Map planning |
| `rapidly-exploring-random-tree` | `hauser-robotic-systems`, `sakai-pythonrobotics` | Hauser, Motion Planning in Higher Dimensions, RRT; PythonRobotics, RRT |
| `probabilistic-completeness` | `hauser-robotic-systems` | Hauser, Motion Planning in Higher Dimensions, completeness and visibility analysis |
| `path-shortcutting` | `hauser-robotic-systems` | Hauser, Motion Planning in Higher Dimensions, Shortcutting |
| `rewiring-tree` | `hauser-robotic-systems`, `sakai-pythonrobotics` | Hauser, Motion Planning in Higher Dimensions, PRM* and RRT* (rewiring); PythonRobotics, RRT* |

## `map-and-place-together`: Map and place at the same time

| Idea | Sources | Place |
| --- | --- | --- |
| `simultaneous-localisation-and-mapping` | `ben-ari-elements-of-robotics`, `sakai-pythonrobotics`, `al-tawil-visual-slam-robotics` | Ben-Ari §9.5–9.7; PythonRobotics, SLAM |
| `scan-matching` | `sakai-pythonrobotics`, `hauser-robotic-systems`, `lee-lidar-odometry-survey` | PythonRobotics, ICP Matching; Hauser, Calibration, rigid point set matching; Lee et al., abstract |
| `landmark-slam` | `sakai-pythonrobotics` | PythonRobotics, EKF SLAM (state and covariance of pose and landmarks) and FastSLAM 1.0 |
| `loop-closure` | `al-tawil-visual-slam-robotics` | Al-Tawil et al. §2.4, loop closure |
| `graph-slam` | `sakai-pythonrobotics`, `al-tawil-visual-slam-robotics` | PythonRobotics, Graph based SLAM; Al-Tawil et al. §2.4, graph optimisation |
| `visual-slam` | `al-tawil-visual-slam-robotics` | Al-Tawil et al. §2.1–2.3, keyframes and bundle adjustment |

## `mixing-senses`: Mixing the senses

| Idea | Sources | Place |
| --- | --- | --- |
| `sensor-fusion` | `yeong-sensor-sensor-fusion-technology`, `sakai-pythonrobotics` | Yeong et al. §3.2 (reducing uncertainty compared with single sensors); PythonRobotics, GPS/IMU fusion |
| `extended-kalman-filter` | `sakai-pythonrobotics` | PythonRobotics, Extended Kalman Filter Localization (motion model, Jacobians, prediction, update) |
| `extrinsic-calibration` | `yeong-sensor-sensor-fusion-technology`, `hauser-robotic-systems` | Yeong et al. §3.1.2, Extrinsic Calibration; Hauser, Calibration, camera extrinsics |
| `levels-of-fusion` | `yeong-sensor-sensor-fusion-technology`, `fayyad-sensor-fusion` | Yeong et al. §3.2, high-level, low-level and mid-level fusion |
| `satnav-denied-navigation` | `jarraya-satnav-denied` | Abstract at Crossref (absolute and relative localisation; no single sensor is enough); full text after 3 January |

## `how-to-hold`: Hold, push, fit in

| Idea | Sources | Place |
| --- | --- | --- |
| `force-closure` | `hua-learning-for-a-robot` | Hua et al. §2, on force closure and shape closure |
| `grasp-pose` | `wolf-diffusion-manipulation`, `hua-learning-for-a-robot` | Wolf et al. (many equally valid grasps; grasp prediction); Hua et al. §2 |
| `known-and-unknown-objects` | `kleeberger-learning-grasping` | Abstract at Crossref (model-based and model-free grasping); full text after 3 January |
| `learned-grasping` | `platt-grasp-learning`, `han-deep-reinforcement-manipulation` | Platt, abstract (novel objects from piles of clutter); Han et al. (network that predicts grasp success) |
| `slide-or-tip` | `baker-engineering-statics` | Engineering Statics §9.2, Slipping vs. Tipping (a pushed box stays, slides or tips on its corner; the smaller of the two limits decides); that a higher push tips sooner follows from the torque there |
| `fit-into-a-hole` | `asada-introduction-robotics` | Asada, lecture notes, ch. 9, §9.1.1, Example 9.1 and Table 9.1.1 (pulling a peg out of a hole; speed along the hole, force across it) |
| `in-hand-manipulation` | `han-deep-reinforcement-manipulation` | Han et al. §6.1, Sim-to-Real (in-hand turning of an object, moved from simulation to a physical hand) |

## `walking`: Walking

| Idea | Sources | Place |
| --- | --- | --- |
| `static-balance` | `baker-engineering-statics` | Engineering Statics §9.2, Check tipping (a body tips when the force that supports it would have to act beyond its edge), and §9.1 (that force sits below the centre of gravity as long as nothing pushes); from the box to the feet is our step |
| `leg-gait` | `ambe-multi-legged-wave-gaits` | Ambe et al., abstract and introduction (direct, retrograde and source waves) |
| `leg-oscillator` | `ambe-multi-legged-wave-gaits` | Ambe et al., introduction and §2.2 |
| `gait-from-feeling` | `ambe-multi-legged-wave-gaits` | Ambe et al., abstract and discussion |
| `inverted-pendulum-walking` | `firouzi-biomechanical-models`, `bao-reinforcement-learning-bipedal` | Firouzi et al., Rigid conceptual models; Bao et al., introduction (LIPM) |
| `walking-in-layers` | `bao-reinforcement-learning-bipedal` | Bao et al., §III, hierarchical frameworks |

## `soft-bodies`: Soft bodies

| Idea | Sources | Place |
| --- | --- | --- |
| `soft-actuator` | `jung-untethered-soft-actuators`, `zaidi-actuation-technologies-soft-robot` | Jung et al., introduction and sections by stimulus; Zaidi et al., abstract |
| `bistable-actuator` | `chi-bistable-multistable-actuators-soft` | Chi et al., abstract |
| `untethered-robot` | `jung-untethered-soft-actuators` | Jung et al., abstract and introduction |
| `soft-sensing` | `cao-soft-robots-ai` | The passages on exteroception and proprioception and on skin stretch |
| `soft-robot-model` | `qin-modeling-simulation-dynamics-soft` | Qin et al., abstract (one-dimensional models, finite elements, trade-off) |
| `morphological-computation` | `jung-untethered-soft-actuators`, `dabbagh-3d-printed-microrobots` | The passages on physical intelligence in Jung et al. and Dabbagh et al. |
| `self-healing-robot` | `kashef-tabrizian-self-healing` | Kashef Tabrizian et al., abstract (the five phases) |

## `robots-for-the-body`: Robots for the body

| Idea | Sources | Place |
| --- | --- | --- |
| `exoskeleton` | `kozinc-exoskeletons-work`, `sawicki-exoskeleton-expansion` | Kozinc et al.; Sawicki et al., abstract and introduction |
| `walking-assistance` | `sawicki-exoskeleton-expansion` | Sawicki et al., introduction (Malcolm et al. 2013, 6 per cent, ankle) |
| `movement-intention` | `baud-control-strategies-lower-limb` | Baud et al., high-level control |
| `myoelectric-prosthesis` | `engels-natures-masterpiece` | Engels et al., on myoelectric prostheses, Fig. 3 |
| `prosthesis-feedback` | `engels-natures-masterpiece`, `sensinger-prosthesis-feedback` | Engels et al., on feedback; Sensinger and Dosen, introduction and incidental feedback |
| `teleoperation` | `cepolina-robotically-assisted-surgery`, `papadopoulos-capture-space` | Surgery review, on Zeus (tremor filter) and the New York–Strasbourg operation of 2001; Papadopoulos et al., introduction (time delays) |
| `surgical-robot` | `cepolina-robotically-assisted-surgery` | Surgery review, abstract, introduction and the section on da Vinci |

## `teams`: Robot teams

| Idea | Sources | Place |
| --- | --- | --- |
| `decentralised-robot-control` | `duan-animal-collective-behaviors-swarm`, `orr-multi-agent-deep-reinforcement-learning` | Duan et al., centralised, distributed and hybrid control; Orr and Dutta §2–3 |
| `robot-formation` | `schranz-swarm-robotic-behaviors-applications`, `duan-animal-collective-behaviors-swarm` | Schranz et al. §2.1.2, coordinated motion |
| `robot-consensus` | `schranz-swarm-robotic-behaviors-applications` | Schranz et al. §2.1.3, consensus; §2.2.2, distributed consensus |
| `robot-task-allocation` | `orr-multi-agent-deep-reinforcement-learning`, `schranz-swarm-robotic-behaviors-applications` | Orr and Dutta §3.4; Schranz et al. §2.1.3 |
| `multi-robot-coverage` | `orr-multi-agent-deep-reinforcement-learning`, `chung-robotic-depths` | Orr and Dutta §3.1, Coverage and Exploration; Chung et al., abstract (teams underground) |

## `robots-on-the-road`: Robots on the road

| Idea | Sources | Place |
| --- | --- | --- |
| `driving-automation-levels` | `yeong-sensor-sensor-fusion-technology` | Yeong et al. §1 and Fig. 1 (SAE J3016) |
| `self-driving-pipeline` | `fayyad-sensor-fusion`, `hu-decisions-self-driving` | Fayyad et al., introduction (perception, localisation and mapping, path planning, control) |
| `driving-decisions` | `hu-decisions-self-driving` | Hu et al. §2.1 (rule-based, state-transition and game-theory methods) |
| `planning-under-uncertainty` | `hu-decisions-self-driving` | Hu et al. §2.1.2 (partially observable decision processes, belief updates, hidden road users) |
| `sensors-in-bad-weather` | `vargas-sensors-weather` | Vargas et al. §3.1 and Fig. 9 (rain, LiDAR and radar) |
| `driving-tests-in-simulation` | `hu-decisions-self-driving` | Hu et al., section on datasets and simulation platforms |

## `learning-robots`: Learning robots

| Idea | Sources | Place |
| --- | --- | --- |
| `imitation-learning` | `hua-learning-for-a-robot` | Hua et al. §4 and §4.1, Behavior Cloning |
| `compounding-errors` | `capuano-robot-learning-tutorial` | Capuano et al. §4, compounding errors and covariate shift; DAgger |
| `robot-reinforcement-learning` | `hua-learning-for-a-robot`, `han-deep-reinforcement-manipulation` | Hua et al. §3; Han et al. §6 and §6.1 |
| `robot-reward-design` | `han-deep-reinforcement-manipulation` | Han et al. §6.2, Reward Engineering |
| `inverse-reinforcement-learning` | `hua-learning-for-a-robot` | Hua et al. §4.2, Inverse Reinforcement Learning |
| `robot-model-learning` | `lee-robot-model-identification-learning` | Lee et al., abstract (identification with geometry and physics-based knowledge) |

## `from-simulation-to-reality`: From simulation to reality

| Idea | Sources | Place |
| --- | --- | --- |
| `robot-simulation` | `hauser-robotic-systems`, `han-deep-reinforcement-manipulation` | Hauser, Robot Dynamics; Han et al. §6.1 |
| `reality-gap` | `han-deep-reinforcement-manipulation`, `bao-reinforcement-learning-bipedal` | Han et al. §6.1, Sim-to-Real; Bao et al. §IV |
| `domain-randomisation` | `capuano-robot-learning-tutorial`, `han-deep-reinforcement-manipulation` | Capuano et al. §3 (domain randomisation); Han et al. §6.1 (dynamics randomisation, DROPO) |
| `learning-transfer-to-robots` | `hua-learning-for-a-robot`, `bao-reinforcement-learning-bipedal` | Hua et al. §5, Transfer Learning; Bao et al. §II-A, residual learning |

## `under-water-and-in-space`: Under water and in space

| Idea | Sources | Place |
| --- | --- | --- |
| `underwater-robots` | `bell-deep-seafloor` | Deep-Submergence Vehicles, on ROVs and AUVs |
| `ocean-float` | `greenan-argo-robots` | The text on the ten-day cycle, Fig. 2A |
| `pressure-resilient-robot` | `li-deep-sea-soft-robots`, `bell-deep-seafloor` | Li et al., the part on hydraulic soft actuators (water inside balances the pressure outside) and the part on pressure resilience (snailfish skull, electronics spread out in a soft body, Fig. 3); the hippo comparison in the seafloor article |
| `underwater-localisation` | `bae-marine-vehicles`, `sorensen-localization-problem-underwater` | Bae and Hong §3.1.2, Doppler Velocity Log, and §3.1.4, Inertial Navigation System; Sørensen et al., abstract (acoustic positioning systems need a line of sight), full text not opened because the publisher’s site refuses programs |
| `space-robot-arm` | `papadopoulos-capture-space`, `tsiotras-spacecraft-mounted-robotics` | Papadopoulos et al., Free-Floating Space Manipulator Systems |
| `satellite-capture` | `papadopoulos-capture-space` | Papadopoulos et al., introduction (four phases; time delays) |

## `tiny-robots`: Tiny robots

| Idea | Sources | Place |
| --- | --- | --- |
| `swimming-without-gliding` | `sun-micro-nanorobot-medicine` | Introduction to the driving modes (inertial force against viscous force, continuous power) |
| `magnetic-microrobot` | `sun-micro-nanorobot-medicine`, `zhou-magnetically-driven-micro-nanorobots` | Sun et al., on gradient and rotating magnetic fields; Zhou et al. §2.1–2.2 (magnetic force in a gradient, torque in a rotating field) |
| `helical-microswimmer` | `dabbagh-3d-printed-microrobots`, `zhou-magnetically-driven-micro-nanorobots` | Dabbagh et al., helical micromachines and artificial bacterial flagella; Zhou et al. §2 and Fig. 3 (scallop theorem and ways around it) |
| `microrobot-propulsion` | `sun-micro-nanorobot-medicine` | The section on chemical, physical and biological propulsion; the note on toxic propellant |
| `microrobot-printing` | `dabbagh-3d-printed-microrobots` | Dabbagh et al., 3D printing fabrication methods; coated microrobots |

## `people-and-robots`: What people see in robots

| Idea | Sources | Place |
| --- | --- | --- |
| `anthropomorphism` | `phillips-humanlikeness`, `henschel-social-robots` | Phillips and de Visser, abstract (design property against psychological attribution) |
| `uncanny-valley` | `seaborn-weird-uncanny`, `henschel-social-robots` | Seaborn et al. and Henschel et al., on the uncanny valley (Mori) |
| `trust-in-robots` | `campagna-trust-robots` | Abstract at Crossref (under-trust and over-trust; how trust is measured) |
| `human-intent-prediction` | `hoffman-human-intent` | Abstract at Crossref (Bayesian inference of goals; direct mapping; limits) |
| `socially-aware-navigation` | `gao-socially-aware-navigation` | Gao and Huang, introduction and §4 (naturalness, discomfort, sociability) |
| `who-is-asked-about-robots` | `seaborn-weird-uncanny` | Seaborn et al., abstract (827 studies in 749 papers) |

## `best-possible-motion`: The best possible motion

| Idea | Sources | Place |
| --- | --- | --- |
| `trajectory-optimisation` | `hauser-robotic-systems` | Hauser, Optimal Control, Trajectory Optimization; Motion Planning in Higher Dimensions, Trajectory optimization |
| `shooting-method` | `hauser-robotic-systems` | Hauser, Optimal Control, Shooting methods, DDP and iLQR |
| `direct-transcription` | `hauser-robotic-systems` | Hauser, Optimal Control, Direct transcription and collocation |
| `motion-local-minimum` | `hauser-robotic-systems` | Hauser, Optimal Control, Local minima; Motion Planning in Higher Dimensions, Trajectory optimization |
| `best-cost-from-everywhere` | `hauser-robotic-systems` | Hauser, Optimal Control, Hamilton-Jacobi-Bellman Equation |
| `nonlinear-mpc` | `hauser-robotic-systems`, `sakai-pythonrobotics`, `schwenzer-model-predictive-control` | Hauser, Optimal Control, Model Predictive Control and Real-time considerations; PythonRobotics, Nonlinear MPC with C-GMRES |

## `turning-without-a-tangle`: Turning without a tangle

| Idea | Sources | Place |
| --- | --- | --- |
| `unit-quaternion` | `sola-quaternion-kinematics`, `hauser-robotic-systems` | Solà, Quaternion kinematics §1–2.4; Hauser, 3D Rotations, Quaternions |
| `rotation-interpolation` | `sola-quaternion-kinematics`, `hauser-robotic-systems` | Solà, Quaternion kinematics §2.7; Hauser, 3D Rotations, Geodesic distance and interpolation |
| `poses-on-a-group` | `sola-micro-lie-theory` | Solà et al., A micro Lie theory, §II and the examples |
| `small-turns-are-flat` | `sola-micro-lie-theory` | Solà et al., A micro Lie theory, tangent space, exponential map, plus and minus operators |
| `uncertain-poses` | `sola-micro-lie-theory` | Solà et al., A micro Lie theory, Uncertainty in manifolds, covariance propagation |
| `error-state-filter` | `sola-quaternion-kinematics` | Solà, Quaternion kinematics §5–6 |

## `robots-that-follow-words`: Robots that follow words

| Idea | Sources | Place |
| --- | --- | --- |
| `averaging-trap` | `capuano-robot-learning-tutorial` | Capuano et al. §4, Fig. 20 (unimodal regressors average across modes) |
| `diffusion-policy` | `wolf-diffusion-manipulation` | Wolf et al., abstract and sections on sampling and trajectory planning |
| `action-chunking` | `capuano-robot-learning-tutorial` | Capuano et al. §4.2, Action Chunking with Transformers |
| `vision-language-action-model` | `capuano-robot-learning-tutorial` | Capuano et al. §5.2, VLAs |
| `shared-robot-experience` | `capuano-robot-learning-tutorial` | Capuano et al. §5.1, Preliminaries: Models and Data (Open-X, DROID) |
| `language-model-planning` | `zhao-multimodal-decision-making`, `wang-language-model-agents` | Multimodal perception review, the systems with an LLM planner (recognition results and motion feasibility); Wang et al., abstract |

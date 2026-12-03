# Architecture

> **Status: proposal.** Target design. Today the code is ROS 1 only and tied to the Toyota HSR.

Three layers. The rule that holds them apart: **the core does not import ROS and does not import
any robot package.**

<!-- diagram: architecture -->
```
Robot profile  ->  Transport (ROS 1 | ROS 2)  ->  Core interfaces  ->  Skills  ->  Tasks
```

## Layers

| Layer | What is in it | Depends on |
|---|---|---|
| **Core** (`core/`) | Interfaces, data types, skills, perception, speech, behaviour trees, tasks | Python only |
| **Transport** (`transport/ros1`, `transport/ros2`) | Nodes, topics, actions and launch files that expose the core; message conversion | Core + one ROS version |
| **Robot profile** (`robots/<name>`) | A YAML description of the robot and adapters that implement the core interfaces with the robot's drivers | Transport + the robot's own packages |

## Core interfaces

A skill talks to the robot only through these. A robot implements the ones it has hardware for.

| Interface | Minimum methods | Capability name |
|---|---|---|
| `Base` | `move_to(pose)`, `move_relative(dx, dy, dtheta)`, `stop()`, `pose()` | `base` |
| `Arm` | `move_to_named(name)`, `move_to_pose(pose)`, `stop()` | `arm` |
| `Gripper` | `open()`, `close()`, `is_holding()` | `gripper` |
| `Head` | `look_at(point)`, `set_pan_tilt(pan, tilt)` | `head` |
| `Camera` | `rgb()`, `depth()`, `intrinsics()` | `rgbd` |
| `Laser` | `scan()` | `laser` |
| `Speaker` | `say(text)` | `speaker` |
| `Microphone` | `listen(timeout)` returns audio | `microphone` |

Data crossing these interfaces uses the core's own types (`Pose`, `Detection`, `Grasp`,
`PointCloud`), not ROS messages. The transport converts at the edge.

## Capabilities

Every skill and every task declares the capabilities it needs. At start-up the runtime compares
them with the robot profile:

- all present: the task is available;
- one missing: the task is listed as **not supported on this robot**, with the missing capability.

A robot with no arm still runs the HRI and navigation tests.

## Task layer

Tasks are **behaviour trees** (`py_trees`, which has no ROS dependency). Leaves are skills.

- Deterministic parts (enter the arena, go to a named place, grasp, place) are plain trees with
  explicit recovery branches. A failed leaf never silently counts as success.
- Open-ended parts (understanding a spoken GPSR command) use a language model **only to produce a
  plan**: an ordered list of skills with arguments, checked against the skill list and the robot's
  capabilities before anything moves. The tree then executes that plan deterministically.

## ROS 1 and ROS 2

The user chooses the ROS version at install time ([install.md](install.md)). Both transports
expose the same skills under the same names, so a task runs unchanged on either.

| | ROS 1 (Noetic) | ROS 2 |
|---|---|---|
| Build | catkin | colcon |
| Proven on | HSR | simulation only, until a ROS 2 robot joins |
| Checked in CI | sim profile, Docker | sim profile, Docker |

## Repository layout (target)

```
core/                 Python package, no ROS
  interfaces/         Base, Arm, Gripper, Head, Camera, ...
  types.py            Pose, Detection, Grasp, ...
  perception/  navigation/  manipulation/  hri/
  skills/             one module per skill
  tasks/              behaviour trees, one per RoboCup test
transport/
  ros1/               catkin package
  ros2/               ament package
robots/
  _template/          copy this to add a robot
  sim/                simulation profile
tools/                install.sh, doctor, conformance
benchmarks/           data sets and scripts for the benchmark rows
docs/
```

Real robots (the HSR) live in their own repositories and are fetched by the install script,
because vendor packages cannot be published here.

## What this replaces

| Today | Target |
|---|---|
| SMACH state machines, YAML-defined (`hsr_task_sm`) | Behaviour trees in `core/tasks` |
| ROSPlan, PDDL, MongoDB knowledge base, ontology | Removed; world state is a typed blackboard |
| Logic inside `rospy` nodes | Logic in `core`, nodes in `transport` |
| HSR imports inside actions | HSR adapters in the HSR profile |
| One model loaded per state | Shared perception services |

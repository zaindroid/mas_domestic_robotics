# Install

> **Status: proposal.** The scripts below are the planned interface; they are not in the
> repository yet.

One script, two questions, then a check.

## 1. Run the installer

```sh
git clone https://github.com/b-it-bots/mas_domestic_robotics
cd mas_domestic_robotics
./tools/install.sh
```

It asks before it builds anything:

| Question | Choices | Effect |
|---|---|---|
| Robot | `sim`, `hsr`, `custom` | `custom` copies `robots/_template` to `robots/<your name>` for you to fill in |
| ROS version | `ros1` (Noetic), `ros2` | builds only that transport: catkin or colcon |

Without prompts: `./tools/install.sh --robot sim --ros ros2`.

What it does: installs the core as a Python package, fetches the robot profile's repositories,
installs their dependencies, builds the chosen transport and writes `config/active.yaml`.

## 2. Check the robot

```sh
./tools/doctor
```

Reads the active robot profile and reports, for every topic, action, service and frame it
declares, whether it is alive. It ends with the list of capabilities found and the tasks that are
available on this robot.

## 3. Prove the integration

```sh
./tools/conformance
```

Exercises every interface the robot declares: drive 1 m and back, move the arm to a named pose,
open and close the gripper, look at a point, say a sentence, grab one RGB-D frame. The result goes
in the robot's row on the [benchmarks](benchmarks.md) page.

## No robot, no ROS

The core runs on a laptop with Python only:

```sh
pip install -e core
pytest core
```

This is enough to work on task logic, command understanding and perception on recorded data.

## Compute

Language and vision models can run on the robot or on a second machine. The profile's `compute`
section says where each service runs; the skills do not change.

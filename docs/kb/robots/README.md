# Robots

The code runs on any robot that has a profile. A profile is a YAML description plus adapters for
the interfaces the robot has.

| Robot | ROS | Capabilities | Conformance | Page |
|---|---|---|---|---|
| Toyota HSR (Lucy) | ROS 1 Noetic | base, arm, gripper, head, rgbd, laser, speaker, microphone | not run yet | [hsr.md](hsr.md) |
| Simulation | ROS 1 or ROS 2 | base, arm, gripper, head, rgbd, laser, speaker | not run yet | [sim.md](sim.md) |
| Your robot | either | what it has | | [add-your-robot.md](add-your-robot.md) |

## What a task does on a robot that lacks something

Each task lists the capabilities it needs. `./tools/doctor` prints which tasks are available:

```
capabilities: base head rgbd laser speaker microphone
tasks:
  hri_challenge        available
  gpsr                 partial: commands that need arm, gripper are refused with a spoken reason
  pick_place_challenge not supported: needs arm, gripper
```

## Where profiles live

`robots/_template` and `robots/sim` are in this repository. A real robot's profile is its own
repository, because it depends on the vendor's packages; the install script fetches it.

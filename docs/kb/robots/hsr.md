# Toyota HSR (Lucy)

The team's competition robot since 2018.

| | |
|---|---|
| Base | omnidirectional |
| Arm | on a lifting torso, moved together with the base (whole-body) |
| Gripper | two-finger, with a suction pad |
| Head | pan and tilt, RGB-D camera, stereo cameras, microphone array |
| Other sensors | 2D laser, hand camera, wrist force-torque |
| ROS | ROS 1 Noetic |

## Install

```sh
./tools/install.sh --robot hsr --ros ros1
./tools/doctor
./tools/conformance
```

The HSR profile is fetched from the team's `mas_hsr` repository. Toyota's own packages need the
HSR community account; the script asks for it.

## Notes for skill writers

- The arm and base move together. The HSR adapter for `Arm.move_to_pose` may move the base; a
  skill must not assume the base stayed still after an arm motion.
- The arm is short. Ask navigation for a pose that puts the object within reach.
- Language and vision models run on a second machine; set it in the profile's `compute` section.

## Status

Runs today on ROS 1 with the competition branch. The profile and adapters described here are
planned: the HSR calls are still inside the skills.

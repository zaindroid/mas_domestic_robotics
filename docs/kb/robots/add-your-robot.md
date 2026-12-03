# Add your robot

Any robot: a commercial platform, a lab prototype, a base with a camera on a pole. You write a
profile; you do not change the core.

## 1. Create the profile

```sh
./tools/install.sh --robot custom --name mybot --ros ros2
```

This copies `robots/_template` to `robots/mybot`.

## 2. Describe the robot

`robots/mybot/robot.yaml`:

```yaml
name: mybot
ros: ros2
capabilities: [base, head, rgbd, laser, speaker, microphone]   # only what it has
frames:
  base: base_link
  map: map
  camera: head_camera_color_optical_frame
topics:
  rgb: /head_camera/color/image_raw
  depth: /head_camera/aligned_depth/image_raw
  camera_info: /head_camera/color/camera_info
  scan: /scan
  cmd_vel: /cmd_vel
navigation:
  action: /navigate_to_pose
named_poses: {}
compute:
  speech: robot
  language_model: laptop
```

## 3. Write the adapters you need

One small class per capability, in `robots/mybot/adapters/`, implementing the interface from
`core/interfaces`. For standard drivers (a velocity topic, a navigation action, a camera topic,
a joint trajectory controller) the template's adapters work once the topic names are set.

| Capability | You implement | Often already covered by the template |
|---|---|---|
| `base` | `Base` | yes, with a navigation action and `cmd_vel` |
| `rgbd`, `laser` | `Camera`, `Laser` | yes, from topics |
| `speaker`, `microphone` | `Speaker`, `Microphone` | yes, from the sound card |
| `head` | `Head` | if it has a pan-tilt trajectory controller |
| `arm`, `gripper` | `Arm`, `Gripper` | if it runs MoveIt; otherwise write it |

## 4. Check and prove

```sh
./tools/doctor         # is everything in robot.yaml alive?
./tools/conformance    # does every interface do what it says?
```

## 5. Publish

Put the profile in its own repository, add a row to the [robots](README.md) page with the
conformance result, and add the repository to the install script's list.

# Lane: interfaces

## Purpose

The contract between the robot and everything else: the abstract robot interfaces, the data types
that cross them, and the capability names.

## Owns

`core/interfaces/**`, `core/types.py`, `core/capabilities.py` and their tests.

## Consumes

Nothing. This lane imports only the Python standard library and `numpy`.

## Produces

- `Base`, `Arm`, `Gripper`, `Head`, `Camera`, `Laser`, `Speaker`, `Microphone` (abstract classes).
- Types: `Pose`, `Twist`, `Image`, `PointCloud`, `Detection`, `Surface`, `Person`, `Grasp`,
  `Audio`.
- `requires(...)`: the declaration a skill or task uses to list its capabilities.
- A fake implementation of every interface, for tests with no robot.

## Quality gates

- `make lane-test LANE=interfaces`.
- The import check: nothing under `core/` imports `rospy`, `rclpy` or a robot package.

## Budgets

| Budget | Value |
|---|---|
| Methods per interface | as few as the skills need; a new method needs a skill that uses it |
| Image and point-cloud types | wrap the buffer, no copy |

## Replacing this lane

An interface change breaks every robot profile. Add a method with a default implementation first;
remove one only after every profile in the robots table has dropped it.

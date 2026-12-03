# Lane: transport

## Purpose

Expose the core on ROS. Two packages that do the same thing: one for ROS 1, one for ROS 2.

## Owns

`transport/ros1/**`, `transport/ros2/**`, `transport/common/**` (shared naming and conversion
tables) and their tests.

## Consumes

The core's interfaces, types and skill registry. The robot profile's `robot.yaml`.

## Produces

- Generic adapters for standard drivers: velocity topic, navigation action, camera and laser
  topics, joint trajectory controller, sound card.
- Every skill as an action, under the same name on both ROS versions: `/skills/<name>`.
- Conversion between core types and messages, without copying image and point-cloud buffers.
- Launch files: `bringup` (skills for the active profile) and `task` (one test).

## Quality gates

- `make lane-test LANE=transport`: conversion round trips.
- `make conformance-sim`: the simulation profile passes on ROS 1 and on ROS 2, in Docker.
- Parity check: both packages expose the same list of skills.

## Budgets

| Budget | Value | Gated |
|---|---|---|
| Logic in a node | none; a node converts and calls the core | review |
| Skill names | identical on both ROS versions | parity check |

## Replacing this lane

A third transport (no ROS at all, or another middleware) is a new folder beside these two that
passes the same conformance test.

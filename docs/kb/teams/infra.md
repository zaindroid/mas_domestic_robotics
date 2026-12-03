# Infra

Make the code install on any robot in one step, and keep `main` working.

## You own

Four lanes: [interfaces](../../lanes/interfaces.md), [transport](../../lanes/transport.md),
[robot profiles](../../lanes/robot-profiles.md) and [tooling](../../lanes/tooling.md).

## What exists today

- A default branch last changed in 2021, with a README, Dockerfile and CI configuration written
  for ROS Kinetic. The CI service it used no longer runs.
- The working code on a competition branch, committed from the robot's shared account.
- Model weights, a database dump, maps and datasets inside git.
- 225 paths that start with one user's home directory.

## First things to do

1. Cut a clean `main` from the competition branch: no large files, no personal data, no copies.
2. The core package skeleton with the interfaces and a CI job that runs `pytest core` with no ROS.
3. The simulation profile and the two transports, each passing the conformance test in Docker.
4. The HSR profile: move every HSR import out of the skills into adapters.
5. `install.sh`, `doctor` and `conformance`.

## How you are measured

Core tests passing with no ROS, conformance on the HSR and in simulation on both ROS versions,
time from a fresh machine to a passing doctor check. See [benchmarks](../benchmarks.md).

## The check that keeps the repo generic

CI fails a pull request when a file under `core/` imports `rospy`, `rclpy` or a robot package, and
when a file has no lane or two lanes in `lanes.yaml`.

# Simulation

A simulated robot in a simulated home, as a normal robot profile. Use it to develop without lab
access and to run the offline benchmarks in CI.

> **Status: planned.** The simulator and world are not chosen yet.

## Install

```sh
./tools/install.sh --robot sim --ros ros2    # or --ros ros1
./tools/doctor
```

## What it is for

- Task dry runs: every RoboCup test from start to finish, with scripted people and speech as text.
- Navigation: named goals in a copy of the lab arena.
- Conformance of both transports on every pull request.

## What it is not for

Grasp success, speech in a noisy hall, and timing. Those rows are measured on a real robot.

## To decide

Which simulator, and whether the simulated robot is an HSR model or a generic mobile manipulator.
A generic one keeps the profile free of vendor packages, so it can run in public CI.

# b-it-bots@Home knowledge base

Start here. This site explains how the team's domestic robotics code is organised, how to install
it on a robot, how work moves from an idea onto the robot, and how a change is judged.

> **Status: proposal.** This describes the target layout of `mas_domestic_robotics`. The code on
> the `german_open_2026` branch does not follow it yet; the [project status](status.md) page says what
> exists today and what is planned.

## What we build

Software that lets a domestic service robot do household tasks: find and move objects, navigate a
home, talk to people and carry out spoken commands. We compete with it in RoboCup@Home.

The code is **robot-independent**. It runs on any domestic robot that provides a small set of
interfaces (base, arm, gripper, head, sensors, speech), on ROS 1 or ROS 2. A robot is added by
writing a profile for it, not by changing the core.

```
 Robot profile ──▶ Transport (ROS 1 or ROS 2) ──▶ Core: interfaces
 (HSR, sim, yours)                                   │
                         Perception ─┐               ▼
                         Navigation ─┼──▶ Skills ──▶ Tasks (behaviour trees) ──▶ RoboCup@Home tests
                         Manipulation┤
                         HRI ────────┘
```

## Tracks and what they own

| Track | Owns (lanes) | Page |
|---|---|---|
| Perception | object, plane and person perception | [tracks/perception.md](tracks/perception.md) |
| Manipulation | grasping, placing, handover, furniture | [tracks/manipulation.md](tracks/manipulation.md) |
| Navigation | mapping, localisation, moving, following | [tracks/navigation.md](tracks/navigation.md) |
| HRI | speech, dialogue, people | [tracks/hri.md](tracks/hri.md) |
| Task | behaviour trees and the RoboCup tests | [tracks/task.md](tracks/task.md) |
| Infra | interfaces, transports, robot profiles, install, CI | [tracks/infra.md](tracks/infra.md) |

A **lane** is a module with one owner, its own tests and a written interface. The team works in these tracks; they are not separate teams. Pick a track, read
its page, then read the lane card of the module you want to work on.

## Your first week

1. Read [how-we-work.md](how-we-work.md) once.
2. Install with the simulation profile: [install.md](install.md). You do not need the robot.
3. Read [architecture.md](architecture.md) and the lane card of your module.
4. Run your lane's tests and its benchmark rows on `main` ([benchmarks.md](benchmarks.md)).
5. Take a small issue in your lane, on a short branch.

## The competition

RoboCup@Home 2026 has one league and all teams run the same tests: General Purpose Service Robot
(GPSR), the Pick and Place Challenge, the Human Robot Interaction Challenge, Restaurant and the
Final. The rulebook is at
[github.com/RoboCupAtHome/RuleBook](https://github.com/RoboCupAtHome/RuleBook). Each test and the
skills it needs are listed on the [Task track page](tracks/task.md).

## Where things are

| I need | Go to |
|---|---|
| How the layers fit together | [architecture.md](architecture.md) |
| To install on a robot or in simulation | [install.md](install.md) |
| To add a new robot | [robots/add-your-robot.md](robots/add-your-robot.md) |
| What a module does and how to replace it | [docs/lanes/](../lanes/README.md) |
| To use a coding agent on this repo | [agents.md](agents.md) |
| Words we use | [glossary.md](glossary.md) |

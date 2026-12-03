# Task

Turn skills into complete RoboCup@Home tests that finish, score, and recover when something fails.

## You own

The [tasks lane](../../lanes/tasks.md): behaviour trees, the planner that turns a spoken command
into a plan, and one tree per test.

## The tests (2026 rulebook)

| Test | What happens | Skills it needs |
|---|---|---|
| GPSR | Three spoken commands, reworded each time, to carry out anywhere in the arena | all of them |
| Pick and Place Challenge | Clear a table, store groceries, serve breakfast; the team chooses which parts | detect, pick, place, open, pour, go to |
| HRI Challenge | Receive guests at the door, introduce and seat them, follow one | listen, ask, recognise person, go to, follow |
| Restaurant | Take and deliver orders in a real, unmapped restaurant | find waving person, ask, carry, navigate unknown space |
| Final | Open demonstration for the top teams | all of them |

A restart during a test keeps the clock running and removes the points scored so far, so a task
that recovers by itself is worth more than a fast one.

## What exists today

- `hsr_task_sm`: SMACH state machines defined in YAML, one per test, with a state tester.
- GPSR: one language-model call that sorts a command into one of a few fixed types.
- Most transitions send `failed` to the same next state as `succeeded`.

## First things to do

1. The same tests as behaviour trees, with an explicit recovery branch for every skill.
2. GPSR as plan-then-execute: the model writes a list of skills with arguments; the plan is
   checked against the skill list and the robot's capabilities; the tree runs it.
3. A dry run of every test in simulation, in CI.

## How you are measured

GPSR command understanding on generated commands, invalid plans reaching execution (must be
zero), every test finishing in simulation. See [benchmarks](../benchmarks.md).

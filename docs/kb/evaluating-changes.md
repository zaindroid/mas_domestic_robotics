# Evaluating a change: test, compare, replace

A new method (a different detector, grasp planner, speech model, planner) is welcome when it is
shown to be better. "Better" is decided by the benchmark rows of its lane, not by a demo.

## The scorecard

Put this in the pull request:

| Row | `main` | This branch | Limit | Robot or data |
|---|---|---|---|---|
| the measure, as named in `benchmarks.yaml` | value | value | from the row | `hsr`, `sim` or the data set |

Below it: the exact command, and the output of both runs.

## Rules

1. Run the row's command on `main` first, on your machine or the robot, and confirm you reproduce
   the current value. If you cannot, say so; that is a finding.
2. Run the same command on your branch with the same data, the same robot and the same number of
   trials.
3. The change is better when it improves its row in the stated direction, stays within the limit,
   and makes no other row of the lane worse.
4. On-robot rows need the trial count the row states (for example 20 grasps). Three good runs are
   not a result.
5. A row with no baseline: the first measurement sets it, with the same rules.

## Replacing a module

Each lane card ends with "Replacing this lane": the interface that must stay the same and the rows
that must not get worse. A replacement keeps the old implementation selectable by a setting until
it has run in a full task on the robot.

## Offline first

Prefer rows that run without the robot: recorded images, recorded audio, the rulebook's command
generator, simulation. They run in CI on every pull request. On-robot rows are run by hand and
their output is pasted into the pull request.

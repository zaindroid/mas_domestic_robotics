# Benchmarks

The current best score for each measure, so a new approach can be compared against it. The data
is in [benchmarks.yaml](benchmarks.yaml); the table below is generated from it.

## Using it

1. Find your lane's rows. Run the row's command on `main` first, to confirm you reproduce the
   current value.
2. Run the same command on your branch, with the same data or the same robot.
3. Your change is better when it improves the row in the stated direction, stays within the
   limit, and does not make another row of your lane worse.
4. Put both outputs in the pull request's scorecard ([evaluating-changes.md](evaluating-changes.md)).

## Updating a record

A row changes only in a pull request that carries the command and its output. Update `current`,
`measured`, `commit` and `source` together. A lower score is never recorded as the new best; a
regression is a finding to fix.

## No baseline yet

Nothing has been measured under this scheme yet, so every row starts empty. The first person to
run a row sets its baseline. The commands are the planned ones; a row whose command does not exist
yet is the first task for that lane.

## Current scores

### tasks

| Measure | Measured on | Current best | Better | Limit | Measured | Command |
|---|---|---|---|---|---|---|
| GPSR command understanding (commands from the rulebook's command generator, text in, plan out) | no robot | **no baseline yet** | higher is better | never lower than the current best | — | `make bench-gpsr` |
| Plans that name a skill or argument the robot does not have | no robot | **no baseline yet** | lower is better | 0 % reach execution | — | `make bench-gpsr` |
| Task dry run, every RoboCup test start to finish | simulation | **no baseline yet** | must pass | every test finishes without a crash | — | `make bench-tasks-sim` |

### perception

| Measure | Measured on | Current best | Better | Limit | Measured | Command |
|---|---|---|---|---|---|---|
| Object detection on the recorded competition object set (mAP at IoU 0.5) | no robot | **no baseline yet** | higher is better | never lower than the current best | — | `make bench-detection` |
| Detection latency per frame on the robot's compute | HSR | **no baseline yet** | lower is better | none yet | — | `make bench-detection-latency` |
| Person re-identification across a 10-person recorded set | no robot | **no baseline yet** | higher is better | none yet | — | `make bench-reid` |

### manipulation

| Measure | Measured on | Current best | Better | Limit | Measured | Command |
|---|---|---|---|---|---|---|
| Grasp success, 20 trials on the lab object set, table height | HSR | **no baseline yet** | higher is better | never lower than the current best | — | `./tools/bench grasp --trials 20` |
| Place success on a shelf, 20 trials | HSR | **no baseline yet** | higher is better | never lower than the current best | — | `./tools/bench place --trials 20` |
| Pick-and-place cycle time, table to shelf | HSR | **no baseline yet** | lower is better | none yet | — | `./tools/bench pick-place --trials 10` |

### navigation

| Measure | Measured on | Current best | Better | Limit | Measured | Command |
|---|---|---|---|---|---|---|
| Named-goal success, 20 goals in the lab arena | HSR | **no baseline yet** | higher is better | never lower than the current best | — | `./tools/bench nav-goals --trials 20` |
| Named-goal success in simulation | simulation | **no baseline yet** | must pass | 20 of 20 | — | `make bench-nav-sim` |
| Person following, 15 m with one turn, operator not lost | HSR | **no baseline yet** | higher is better | none yet | — | `./tools/bench follow --trials 10` |

### hri

| Measure | Measured on | Current best | Better | Limit | Measured | Command |
|---|---|---|---|---|---|---|
| Speech recognition word error rate on the recorded command set | no robot | **no baseline yet** | lower is better | never higher than the current best | — | `make bench-speech` |
| Spoken name recognition (arbitrary English first names, recorded) | no robot | **no baseline yet** | higher is better | none yet | — | `make bench-names` |
| Time from end of speech to the robot's first word | HSR | **no baseline yet** | lower is better | none yet | — | `./tools/bench dialogue-latency` |

### robot-profiles

| Measure | Measured on | Current best | Better | Limit | Measured | Command |
|---|---|---|---|---|---|---|
| Conformance test, every declared interface | HSR | **no baseline yet** | must pass | every declared interface passes | — | `./tools/conformance` |
| Conformance test, ROS 1 and ROS 2 | simulation | **no baseline yet** | must pass | every declared interface passes on both | — | `make conformance-sim` |

### tooling

| Measure | Measured on | Current best | Better | Limit | Measured | Command |
|---|---|---|---|---|---|---|
| Core unit tests with no ROS installed | no robot | **no baseline yet** | must pass | every test passes | — | `pytest core` |
| Fresh install to a passing doctor check, simulation profile | simulation | **no baseline yet** | lower is better | none yet | — | `time ./tools/install.sh --robot sim --ros ros2 && ./tools/doctor` |

# How we work

## The path of a change

| Stage | Where | Rule |
|---|---|---|
| Branch | `<lane>/<topic>`, for example `perception/open-vocab-detector` | short-lived, one lane |
| Lab | `lab/<lane>-<method>`, for example `lab/manipulation-6dof-grasp` | experiments; never merged directly |
| Prove | lane tests and the lane's benchmark rows | same command on `main` and on your branch |
| Review | pull request into `main` | CI green, the lane owner approves |
| Main | `main` | the one integration branch |
| Sim | simulation profile | conformance and the task dry run pass |
| Robot | the lab arena | checked on the robot before a competition branch is cut |

## Rules

- **One owner per file.** `lanes.yaml` says which lane owns every file. No personal copies:
  `receptionist_<name>.py` is a branch, not a file.
- **The core imports no ROS and no robot package.** CI refuses a change that does.
- **A replacement needs a scorecard.** Numbers before and after, on the same data, in the pull
  request ([evaluating-changes.md](evaluating-changes.md)).
- **No weakened checks.** A failing or flaky test is reported and fixed at its cause.
- **No large files in git.** Model weights, maps of real buildings, datasets and audio go to the
  team's storage; the repository holds a download script and a checksum.
- **No personal data in git.** No photos or recordings of people. Faces saved by the robot during
  a run are deleted after the run.
- **Commit as yourself.** Not from the robot's shared account.

## Competition branches

A competition gets a branch cut from `main` (`competition/german-open-2027`). Fixes made at the
venue are committed there, and after the event each one is either brought back to `main` through a
normal pull request or dropped. The branch is then archived as a tag.

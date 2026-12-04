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

Seven rules, with examples and the reason for each, are on the [working rules](working-rules.md) page.

## Competition branches

A competition gets a branch cut from `main` (`competition/german-open-2027`). Fixes made at the
venue are committed there, and after the event each one is either brought back to `main` through a
normal pull request or dropped. The branch is then archived as a tag.

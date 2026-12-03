# Working with coding agents

You may use a coding agent (hosted or a local model) on this repository. The
agent follows the same rules as you. This page tells you how to give it those rules.

## What the repository gives an agent

| File | Purpose |
|---|---|
| `AGENTS.md` (repository root) | The rules below, read automatically by most agents |
| `docs/llms.txt` | An index of these pages as plain Markdown links |
| `lanes.yaml` | Which lane owns every file, and each lane's test command |
| `docs/lanes/<lane>.md` | The lane's interface, tests and budgets |
| `docs/kb/benchmarks.yaml` | The rows a change is judged by, with their commands |

## Rules for an agent (the content of `AGENTS.md`)

```text
This is mas_domestic_robotics: robot-independent software for domestic service robots.

Before changing anything:
1. Read docs/kb/architecture.md and the lane card in docs/lanes/ for the files you will touch.
2. Find the lane of each file in lanes.yaml. Stay in one lane per branch.

Hard rules:
- Nothing under core/ imports rospy, rclpy, or any robot package (hsrb_*, mas_hsr_*).
- Skills use only the interfaces in core/interfaces. Robot-specific code goes in a robot profile.
- Every skill and task declares the capabilities it needs.
- Do not add files larger than 1 MB, model weights, datasets, audio, or images of people.
- Do not copy a file to make a variant. Change it on a branch.
- Do not skip, delete or loosen a failing test. Report it.
- Do not push, and do not change files outside the lane, without asking the person you work for.

To check your work:
- pytest core                     (no ROS needed)
- make lane-test LANE=<lane>      (the lane's own tests)
- the lane's rows in docs/kb/benchmarks.yaml, on main and on your branch

When you are done, report: the files changed, the commands run and their output.
```

## A prompt to start a task

Replace the parts in angle brackets.

```text
Work in the <lane> lane of mas_domestic_robotics on branch <lane>/<topic>.
Goal: <one sentence>.
Read AGENTS.md, docs/kb/architecture.md and docs/lanes/<lane>.md first.
Write the test before the change. Run `make lane-test LANE=<lane>` and show me the output.
Do not touch files outside this lane; if you need to, stop and tell me which and why.
```

## What an agent cannot check for you

On-robot benchmark rows, and anything about safety around the robot. Run those yourself, with the
emergency stop in reach.

# Lane: tooling

## Purpose

Everything around the code: installing it, checking a robot, running benchmarks, CI, and this
documentation site.

## Owns

`tools/**`, `Makefile`, `.github/**`, `lanes.yaml`, `scripts/build_kb_site.py`, `docs/kb/site/**`,
`AGENTS.md`, `docs/llms.txt`.

## Produces

- `tools/install.sh`: asks for the robot and the ROS version, then builds.
- `tools/doctor`: is everything the active profile declares alive?
- `tools/conformance`: does every declared interface behave?
- `tools/bench <row>`: runs an on-robot benchmark row and prints the scorecard line.
- `make lane-test LANE=<name>`, `make lanes-check`, `make import-check`.
- CI: core tests with no ROS, lane ownership, import check, both transports in Docker with the
  simulation profile, the documentation build.

## Quality gates

- Rows: core tests with no ROS; fresh install to a passing doctor check.
- The documentation build fails on a link to a page or file that does not exist.

## Budgets

| Budget | Value | Gated |
|---|---|---|
| File size in git | 1 MB | CI |
| CI time on a pull request | none yet | target |

## Replacing this lane

Keep the command names; students and their coding agents rely on them.

# Lane: manipulation

## Purpose

Change where things are: pick, place, hand over, receive, pour, open doors and drawers.

## Owns

`core/manipulation/**`, the skills `pick`, `place`, `hand_over`, `receive`, `pour`, `open`,
`close`, their tests, and `benchmarks/manipulation/**`.

## Consumes

`Arm`, `Gripper`; `Detection` and `Surface` from perception; a reachable standing pose from
navigation.

## Produces

- `plan_grasps(detection) -> list[Grasp]`, ranked.
- Skills with a result that says why they failed: `not_reachable`, `no_grasp_found`,
  `grasp_lost`, `collision`, so the task tree can choose a recovery.
- `is_holding()` checked after every pick and before every place.

## Needs

`arm`, `gripper`, `rgbd`.

## Quality gates

- `make lane-test LANE=manipulation` with the fake arm and recorded detections.
- Rows, on the robot: grasp success out of 20, place success out of 20, cycle time.

## Budgets

| Budget | Value | Gated |
|---|---|---|
| Retries inside a skill | at most 2, each from a different approach | tests |
| Motion without a fresh detection | never; re-detect before each grasp | tests |

## Replacing this lane

Keep the skill names, arguments and failure reasons. Show both on-robot rows with the full trial
count, on the same object set, and list which objects failed.

## Robot notes

A skill must not assume the base stays still during an arm motion: on a whole-body robot such as
the HSR, the `Arm` adapter may move it.

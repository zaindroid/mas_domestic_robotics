# Lane: navigation

## Purpose

Move the robot: to a named place, to a pose, through a door, behind a person, in front of a
person.

## Owns

`core/navigation/**`, the skills `go_to`, `go_to_reach`, `enter_door`, `follow`, `guide`,
`explore`, the named-places format, their tests, and `benchmarks/navigation/**`.

## Consumes

`Base`, `Laser`; `Person` tracks from perception. The planner and localisation are the robot's
own (`move_base`, Nav2 or other), behind `Base.move_to`.

## Produces

- Skills with failure reasons: `blocked`, `goal_occupied`, `lost_localisation`, `person_lost`.
- `places.yaml`: named places per venue, with a standing pose and, for furniture, the surface.
- `go_to_reach(target)`: a standing pose from which the arm reaches the target.

## Needs

`base`. `laser` or `rgbd` for obstacle checks.

## Quality gates

- `make lane-test LANE=navigation` with the fake base.
- Rows: named-goal success in simulation (must stay 20 of 20) and on the robot, following.

## Budgets

| Budget | Value | Gated |
|---|---|---|
| Recovery | explicit in the tree; no silent retry loops inside the skill | tests |
| Speed near people | set per robot in the profile | profile |

## Replacing this lane

The skills keep their names and failure reasons. A new planner is a change in the robot profile or
transport, not here, and is judged by the same named-goal rows.

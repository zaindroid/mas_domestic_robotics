# Lane: robot-profiles

## Purpose

What a robot profile is, the template to start one, and the simulation profile.

## Owns

`robots/_template/**`, `robots/sim/**`, `robots/schema.yaml` and their tests. Real robots' profiles
are owned in their own repositories.

## Consumes

The interfaces lane; the transport lane's generic adapters.

## Produces

- `robot.yaml` format: name, ROS version, capabilities, frames, topics, actions, named poses,
  limits, compute.
- The template: a profile that works for a robot with standard drivers once the names are set.
- The simulation profile.
- The list of known robot repositories the install script can fetch.

## Quality gates

- `make lane-test LANE=robot-profiles`: the template and sim profiles validate against the schema.
- Rows: conformance on the HSR; conformance in simulation on both ROS versions.

## Budgets

| Budget | Value | Gated |
|---|---|---|
| Vendor packages in this repository | none | import check |
| Fields a profile must fill | only those of the capabilities it declares | schema |

## Replacing this lane

A change to the `robot.yaml` format ships with a migration for every profile in the robots table.

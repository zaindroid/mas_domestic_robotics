# Navigation

Get the robot where it needs to be, safely, in a home with people in it.

## You own

The [navigation lane](../../lanes/navigation.md): mapping, localisation, moving to named places,
passing doors, following and guiding a person.

## What exists today

- `move_base` with DWA or elastic-band local planners and AMCL localisation, on a 2D map.
- Named navigation goals in YAML files, one set per venue.
- A door-open check and an enter-door action.
- Person following driven by a tracked target topic.

## What the competition needs

- Reach named rooms and furniture reliably, around chairs, bags and people.
- Stand at a pose from which the arm can reach a surface (with manipulation).
- Follow a person out of the arena and guide a person to a place.
- Work in a restaurant the robot has never mapped: find a waving customer and get to them.

## First things to do

1. The `Base` interface and a navigation skill that does not depend on `move_base` types, so a
   ROS 2 robot with Nav2 runs the same tasks.
2. A simulation world of the lab arena for the offline named-goal benchmark.
3. Recovery that is explicit in the behaviour tree: re-plan, back off, ask a person to move.

## How you are measured

Named-goal success out of 20 (robot and simulation), following without losing the operator. See
[benchmarks](../benchmarks.md).

## You depend on

Perception for people and obstacles the laser does not see.

# Manipulation

Pick things up, put them down, hand them over, and open what is in the way.

## You own

The [manipulation lane](../../lanes/manipulation.md): grasp planning, pick, place, handover,
pouring, doors and drawers.

## What exists today

- A pickup action with two fixed strategies, top grasp and sideways grasp, chosen by a parameter.
- Picking the closest cluster on a plane at a fixed height above the table. The robot does not
  know which object it is holding.
- Place, handover, push/pull and handle-opening actions, written for the HSR.
- A simple grasp planner and learned motion primitives (DMP) from earlier years.

## What the competition needs

The Pick and Place Challenge combines storing groceries, serving breakfast and clearing the table.
From those earlier tests, expect to:

- pick a named object, including small, flat and transparent ones;
- place it in a chosen spot on a shelf, next to similar objects;
- handle cutlery, plates and bowls;
- open a cabinet door, a drawer or a dishwasher;
- pour, and carry without spilling.

## First things to do

1. Pick a specific detected object, with a grasp computed from its shape, not the nearest cluster.
2. Verify the grasp (gripper width, vision) and retry from a different approach on failure.
3. Move every HSR call behind the `Arm` and `Gripper` interfaces.

## How you are measured

Grasp success out of 20, place success out of 20, pick-and-place cycle time. These rows are run on
the robot. See [benchmarks](../benchmarks.md).

## You depend on

Perception for object poses and free placing regions; navigation to stand where the object is
reachable.

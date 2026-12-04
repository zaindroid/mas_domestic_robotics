# Lanes

A lane is a module with one owner, its own tests and a written interface. `lanes.yaml` at the
repository root says which lane owns every file.

| Lane | Track | What it is |
|---|---|---|
| [interfaces](interfaces.md) | Infra | the robot interfaces and data types everything else uses |
| [perception](perception.md) | Perception | objects, surfaces, people |
| [manipulation](manipulation.md) | Manipulation | pick, place, handover, open |
| [navigation](navigation.md) | Navigation | go to, follow, guide |
| [hri](hri.md) | HRI | listen, say, ask, recognise people |
| [tasks](tasks.md) | Task | behaviour trees and the RoboCup tests |
| [transport](transport.md) | Infra | the ROS 1 and ROS 2 packages |
| [robot-profiles](robot-profiles.md) | Infra | the profile format, the template, simulation |
| [tooling](tooling.md) | Infra | install, doctor, conformance, benchmarks, CI |

## Every lane card has the same sections

Purpose, Owns, Consumes, Produces, Needs (capabilities), Quality gates, Budgets, Replacing this
lane.

## Rules

- A file belongs to exactly one lane. CI refuses a file with no lane or two.
- A change to another lane's file goes through that lane's owner.
- A change to an interface in the interfaces lane needs the owners of every lane that uses it.
- How owners are named, and who covers for them, is proposed on the
  [working rules](../kb/working-rules.md) page.

## A lane becomes real when

It has an owner, its tests run with `make lane-test LANE=<name>`, and at least one of its
benchmark rows has a baseline.

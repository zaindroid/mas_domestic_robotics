# Glossary

| Word | Meaning |
|---|---|
| Adapter | Code in a robot profile that implements one core interface with that robot's drivers |
| Behaviour tree | A tree of conditions and actions that is ticked repeatedly; how tasks are written |
| Capability | Something a robot has: `base`, `arm`, `gripper`, `head`, `rgbd`, `laser`, `speaker`, `microphone` |
| Conformance test | A fixed script that exercises every interface a robot declares |
| Core | The Python package with interfaces, skills and tasks; no ROS, no robot code |
| Doctor | The check that every topic, action and frame in the active profile is alive |
| GPSR | General Purpose Service Robot, the RoboCup@Home test with spoken commands |
| HSR | Toyota Human Support Robot; our robot, named Lucy |
| Lane | A module with one owner, its own tests and a written interface |
| Lane card | The page in `docs/lanes` that describes a lane |
| Profile | The description of one robot: a YAML file plus adapters |
| Scorecard | The before-and-after table of benchmark rows in a pull request |
| Skill | One reusable robot ability, for example `pick`, `go_to`, `find_person`, `ask` |
| Task | A full RoboCup@Home test or demo, built from skills |
| Transport | The ROS 1 or ROS 2 package that exposes the core as nodes, topics and actions |

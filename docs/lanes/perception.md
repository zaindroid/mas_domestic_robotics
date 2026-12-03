# Lane: perception

## Purpose

Objects, surfaces and people from camera and depth data, as one shared service that every skill
calls.

## Owns

`core/perception/**`, the perception skills (`detect_objects`, `find_surface`, `find_person`,
`describe_person`), their tests, and `benchmarks/perception/**`.

## Consumes

`Camera`, `Head` (to look where it is told). Model weights from the team's storage, by checksum.

## Produces

- `detect(image, depth, classes=None, prompt=None) -> list[Detection]`: known classes, or an
  open-vocabulary prompt.
- `segment_surfaces(cloud) -> list[Surface]`, with free regions for placing.
- `track_people(image, depth) -> list[Person]`, `reidentify(person, gallery)`.
- `ask_image(image, question, choices) -> str`: a constrained answer from a vision-language model.

## Needs

`rgbd`. `head` is optional: without it, the skill asks navigation to turn the base.

## Quality gates

- `make lane-test LANE=perception` on recorded frames.
- Rows: detection mAP on the recorded object set, detection latency, re-identification accuracy.

## Budgets

| Budget | Value | Gated |
|---|---|---|
| Models loaded | one instance per model, shared by all skills | by design |
| Detection latency | none yet | target, after the first baseline |

## Replacing this lane

Keep the four functions above and the `Detection`, `Surface` and `Person` types. Show the mAP row
on the same recorded set, and the latency row on the robot's compute. The old detector stays
selectable by a setting until the new one has run a full Pick and Place test.

## Carried over from the old code

Plane segmentation and clustering from `mas_perception_libs` stay as the geometric fallback for
objects no detector names.

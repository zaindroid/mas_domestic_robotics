# Perception

Tell the rest of the robot what is in front of it: objects, surfaces, furniture and people.

## You own

The [perception lane](../../lanes/perception.md): object detection, plane and surface
segmentation, object pose, person detection and re-identification.

## What exists today

- Plane segmentation and point-cloud clustering (`mdr_cloud_object_detection`,
  `mas_perception_libs`): finds things standing on a surface, without knowing what they are.
- YOLO weights copied into several folders, each task state loading its own model.
- A vision-language model service that answers fixed questions about an image.
- Older Keras and torchvision classifiers that are no longer used in competition.

## What the competition needs

- Detect and name the competition objects, and group them by category (for placing groceries next
  to similar items).
- Detect objects the robot was not trained on, from a spoken description.
- Find free space on a shelf or table to place an object.
- Recognise a person again after they have moved, and describe them.

## First things to do

1. One shared detection service that every skill calls, in place of a model per state.
2. A recorded image set of the competition objects, with labels, for the offline benchmark.
3. Open-vocabulary detection behind the same interface, compared against the current detector on
   that set.

## How you are measured

Detection mAP on the recorded set, detection latency on the robot, person re-identification
accuracy. See [benchmarks](../benchmarks.md).

## You hand over

`Detection` (label, score, 2D box, 3D pose, point cloud) and `Surface` (plane, extent, free
regions) to manipulation and tasks; `Person` (track id, pose, features) to HRI and navigation.

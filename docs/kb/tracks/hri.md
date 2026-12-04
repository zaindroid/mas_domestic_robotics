# HRI (human-robot interaction)

Hear people, understand them, answer, and know who is who.

## You own

The [HRI lane](../../lanes/hri.md): speech recognition, speech output, dialogue, recognising and
describing people, gestures.

## What exists today

- A Whisper speech-to-text service and a dialogue service using a local language model through
  Ollama, both running on a second laptop.
- Face saving and recognition for the receptionist task, and a re-identification server.
- Gesture detection.
- Older code using online speech services, Sphinx, Vosk, Rasa and spaCy, in many copied variants.

## What the competition needs

The Human Robot Interaction Challenge (formerly Receptionist):

- notice a doorbell or a knock;
- learn a guest's name and favourite drink, where the name can be any English first name;
- introduce guests to each other;
- follow a guest a short way at the end.

Check the current rulebook for the exact steps and their points.

And in every test: understand a command in a noisy hall, and say clearly what the robot is doing.

## First things to do

1. One speech service and one dialogue service behind the `Microphone` and `Speaker` interfaces;
   delete the variants.
2. A recorded audio set (commands, names, hall noise) for the offline speech benchmark.
3. Confirmation: the robot repeats what it understood and accepts a correction.

## How you are measured

Word error rate on the recorded set, spoken-name accuracy, time from end of speech to first word.
See [benchmarks](../benchmarks.md).

## Privacy

Faces and voices are personal data. Nothing recorded from a person is committed to git or kept
after the run.

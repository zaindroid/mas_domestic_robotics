# Lane: hri

## Purpose

Speech in, speech out, dialogue, and knowing people: who they are, what they said, what they are
pointing at.

## Owns

`core/hri/**`, the skills `listen`, `say`, `ask`, `confirm`, `learn_person`, `recognise_person`,
`detect_gesture`, `wait_for_doorbell`, their tests, and `benchmarks/hri/**`.

## Consumes

`Microphone`, `Speaker`; `Person` tracks and `ask_image` from perception. Speech and language
models, on the machine named in the profile's `compute` section.

## Produces

- `listen(timeout) -> Utterance` (text, confidence, language).
- `ask(question, expect=...)`: asks, listens, and returns a typed answer (a name, a drink, yes or
  no), with a confirmation turn when confidence is low.
- `say(text)`: returns when the robot has finished speaking.
- People memory for one run: name, drink, appearance. Cleared when the run ends.

## Needs

`microphone`, `speaker`. `rgbd` for the people skills.

## Quality gates

- `make lane-test LANE=hri` on recorded audio, with speech as text for dialogue tests.
- Rows: word error rate, spoken-name accuracy, time to first word.

## Budgets

| Budget | Value | Gated |
|---|---|---|
| Works without internet | yes; no online speech service in a competition path | tests |
| Personal data kept after a run | none | tests |

## Replacing this lane

Keep the skill names and the `Utterance` type. Show the word-error-rate and name rows on the same
recorded set, and time to first word on the robot.

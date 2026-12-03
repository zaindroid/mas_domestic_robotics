# Lane: tasks

## Purpose

Whole tests and demos, built from skills: behaviour trees, the planner for spoken commands, and
the blackboard that holds what the robot knows during a run.

## Owns

`core/tasks/**`, `core/planner/**`, `core/skills/registry.py`, their tests, and
`benchmarks/tasks/**`.

## Consumes

Every skill, through the skill registry. A language model for planning.

## Produces

- One behaviour tree per test: `gpsr`, `pick_place_challenge`, `hri_challenge`, `restaurant`,
  `final`, plus `inspection` and demos.
- `plan(command) -> list[Step]`: skills with arguments, from a spoken command.
- `validate(plan, capabilities) -> ok | reasons`: every step is a registered skill, every argument
  is a known place, object or person, every capability is present.
- The run log: each tick's skill, arguments, result and duration, for replay.

## How a spoken command runs

<!-- diagram: gpsr -->
```
operator -> listen -> confirm -> plan -> validate -> execute -> skills -> say
```

1. `listen` and `confirm` give the command as text.
2. `plan` asks the model for steps, restricted to the skill registry.
3. `validate` checks the plan. An invalid plan is never executed; the robot says what it cannot do.
4. The tree executes the steps in order. Each step has a recovery branch.
5. The robot reports the result and returns to the operator.

## Quality gates

- `make lane-test LANE=tasks`: every tree runs with fake skills, including each failure branch.
- Rows: GPSR understanding on generated commands, invalid plans executed (zero), dry run in
  simulation.

## Budgets

| Budget | Value | Gated |
|---|---|---|
| A failed skill treated as success | never | tests |
| Model calls while moving | none; plan first, then act | by design |
| Time limit awareness | each tree knows the test's time limit and skips optional parts | tests |

## Replacing this lane

A different planner or tree library keeps `plan`, `validate` and the tree names. Show the GPSR
rows on the same generated command set, with the list of commands that changed result.

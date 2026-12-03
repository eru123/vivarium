# 0015: The six-phase task model

- **ID:** 0015
- **Date:** 2026-12-04T00:35:50+08:00
- **Status:** Accepted
- **Scope:** task execution, operations
- **Deciders:** Jericho Aquino (project owner)
- **References:** [task-model.md](../task-model.md), [theory.md](../theory.md)

## Context

The soma needs an operational theory. The robot dry run produced a six-phase model: wake up, stand up, localize, orient, plan, execute. The robot is an analogy. The real target is a desktop or server app.

## Decision

The task model has six phases:

1. **Wake up.** The soma is in a low-power state. The homeostat detects the task, wakes the soma, and allocates cortexes.
2. **Stand up.** The soma initializes its cortexes and checks their health. It establishes a stable baseline.
3. **Localize.** The soma discovers its state: where it is, what it has, what its resources are, what its budget is.
4. **Orient.** The soma discovers what it can access: permissions, tools, APIs, services. It builds a map of the environment.
5. **Plan.** The soma chooses a strategy: fastest or safest, long-running or shortcut, depending on circumstances.
6. **Execute.** The soma runs the task, monitors progress and health, and replans if something fails.

## Rationale

The model exercises the core claims: multi-cortex coordination, discovery, repair, planning, safety. It is concrete enough to design against and abstract enough to apply to a desktop or server app.

## Alternatives considered

- **A single-step task model.** Rejected: too thin to exercise the architecture.
- **A full robot implementation.** Rejected: not the target. The robot is an analogy.

## Consequences

The architecture needs a task graph, shared state, and replanning. The desktop or server translation is the first test case. The homeostat allocates cortexes per phase.

## Implementation notes

The six phases are options. The soma selects a phase and executes it until termination. The shared state holds the task, pose, map, plan, and sensor readings.

## Revisit when

The model does not hold up in a desktop or server app.

## Related decisions

[0011](0011-soma-vivarium-world-ontology.md), [0013](0013-discovery-model-and-dual-mode-exploration.md), [0002](0002-two-clock-architecture.md)

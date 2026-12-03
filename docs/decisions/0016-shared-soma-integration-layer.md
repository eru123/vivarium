# 0016: The shared soma as the integration layer

- **ID:** 0016
- **Date:** 2026-12-04T00:35:50+08:00
- **Status:** Accepted
- **Scope:** soma integration, coordination
- **Deciders:** Jericho Aquino (project owner)
- **References:** [ontology.md](../ontology.md), [architecture.md](../architecture.md)

## Context

The cortexes are many, but they must work as one organism. They need a shared information space. Without it, they cannot coordinate.

## Decision

The soma is the shared workspace. The pattern is the blackboard or global workspace (Baars, 1988). The shared state holds:

- The task.
- The pose, or the soma's current state.
- The map, or the soma's model of the world.
- The plan.
- The sensor readings.

The cortexes read and write to the shared state. The homeostat coordinates and detects conflicts.

## Rationale

Without a shared state, the cortexes cannot coordinate. The soma is the integration layer. The shared state is what makes the many cortexes one organism.

## Alternatives considered

- **Point-to-point cortex communication.** Rejected: hard to coordinate, many channels.
- **A central controller.** Rejected: single point of failure, not an organism.
- **No shared state.** Rejected: the cortexes would be isolated agents, not one soma.

## Consequences

The shared state representation is an open question. The homeostat's arbitration becomes central. The action contract must mediate reads and writes.

## Implementation notes

The shared state is versioned. The cortexes read and write through the action contract. The homeostat resolves conflicts.

## Revisit when

The shared state becomes a bottleneck or a conflict source.

## Related decisions

[0011](0011-soma-vivarium-world-ontology.md), [0015](0015-six-phase-task-model.md), [0003](0003-action-contract.md)

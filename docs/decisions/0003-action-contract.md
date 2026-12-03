# 0003: Explicit, typed, versioned action contract

- **ID:** 0003
- **Date:** 2026-12-03T18:23:45+08:00
- **Status:** Accepted
- **Scope:** interface between the slow loop and the fast loop
- **Deciders:** Jericho Aquino (project owner)
- **References:** [action-contract.md](../action-contract.md)

## Context

The cortex produces open-textured intentions. The fast loop needs typed, validatable actions. The translation between them is where the architecture either works or dies.

## Decision

An explicit action contract. Typed primitives, preconditions, effects, TTL, invalidation conditions, preemption rules, and validation before enqueueing. The cortex emits goals, not motion-level scripts. Routines expand goals into actions inside the fast loop.

## Rationale

The contract is the joint between deliberation and execution. It is non-retrofittable, so it must be designed first. A typed contract keeps the cortex's job bounded and makes the fast loop's behavior auditable.

## Alternatives considered

- Free-text intentions. Not executable or auditable.
- Direct tool calls. Couples the model to world details.
- No contract. The fast loop becomes a thin executor of unvalidated text.

## Consequences

Requires a schema, validation, a trace, and routine expansion. Limits the cortex to goal selection.

## Implementation notes

Build it first. It shapes the fast loop, the slow loop, the trace, and the memory design.

## Revisit when

A typed contract proves too rigid for the creature's behavior.

## Related decisions

[0002](0002-two-clock-architecture.md), [0006](0006-procedural-layer.md)

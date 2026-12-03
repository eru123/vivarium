# 0006: Reflexes, instincts, and procedural compilation

- **ID:** 0006
- **Date:** 2026-12-03T18:23:45+08:00
- **Status:** Accepted
- **Scope:** fast loop behavior, learning
- **Deciders:** Jericho Aquino (project owner)
- **References:** [procedural-layer.md](../procedural-layer.md)

## Context

If the fast loop is only thresholds, the creature visibly stops being a character between model calls. Character must be expressible without language.

## Decision

Three tiers. Reflexes are fixed and unlearned. Instincts are unlearned, drive-linked expressive primitives. Procedural routines are learned, compiled from repeated intentions, and run without the cortex. Compilation turns deliberate behavior into routine. Decompilation escalates a failing routine back to the cortex.

## Rationale

Produces character in the space between words. Lets competence accumulate. Reduces cortex calls over time. The cortex becomes a teacher and exception-handler.

## Alternatives considered

- A bigger fast loop. Still thresholds.
- All behavior through the cortex. The cortex becomes the creature.
- Hand-coded behaviors only. No learning.

## Consequences

Needs arbitration, audit logging, routine representation, and a v2 build. A bad routine compiler produces confident wrong behavior at high frequency.

## Implementation notes

v1 hand-codes reflexes and instincts. v2 adds procedural learning. Log every compilation and decompilation.

## Revisit when

Compilation does not reduce cortex calls per unit of behavior.

## Related decisions

[0001](0001-llm-as-organ.md), [0003](0003-action-contract.md), [0005](0005-memory-architecture.md)

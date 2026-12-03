# 0005: Episodic, semantic, and procedural memory

- **ID:** 0005
- **Date:** 2026-12-03T18:23:45+08:00
- **Status:** Accepted
- **Scope:** memory
- **Deciders:** Jericho Aquino (project owner)
- **References:** [memory.md](../memory.md)

## Context

The creature needs continuity and learning across model calls. A single context window cannot carry identity, and raw episodic memory becomes noise without consolidation.

## Decision

Three memory types. Episodic memory records what happened, written by the fast loop. Semantic memory records what is true, consolidated by the cortex during reflection. Procedural memory records what to do, compiled from repeated intentions.

## Rationale

Mirrors complementary learning systems. Episodic memory keeps the creature grounded. Semantic memory keeps beliefs stable across calls. Procedural memory lets skill accumulate without the cortex.

## Alternatives considered

- Single context window. Loses identity at every boundary.
- Vector store only. Retrieves but does not consolidate.
- No memory. No continuity.

## Consequences

Requires salience weighting, consolidation schedules, and forgetting. Procedural compilation is v2.

## Implementation notes

Bound the episodic buffer. Schedule consolidation. Keep identity-defining facts outside decay.

## Revisit when

Memory fails to preserve identity or competence.

## Related decisions

[0002](0002-two-clock-architecture.md), [0006](0006-procedural-layer.md)

# 0014: The organ lifecycle

- **ID:** 0014
- **Date:** 2026-12-04T00:35:50+08:00
- **Status:** Accepted
- **Scope:** cortex lifecycle, memory
- **Deciders:** Jericho Aquino (project owner)
- **References:** [ontology.md](../ontology.md), [procedural-layer.md](../procedural-layer.md)

## Context

The soma must adapt its organs to the world. It needs to create, activate, archive, restore, and replace cortexes without losing its history or its skills.

## Decision

The organ lifecycle:

- **Create.** The soma grows or installs a new cortex.
- **Activate.** The cortex starts working.
- **Archive.** The soma deactivates the cortex and stores it.
- **Restore.** The soma reactivates an archived cortex.
- **Replace.** The soma archives the old cortex and activates a new one.

The archive preserves the old organs and their skills.

## Rationale

The soma must adapt without losing its history. The archive preserves what worked. The lifecycle is how the soma changes its body plan.

## Alternatives considered

- **Fixed organ set.** Rejected: it cannot adapt to a changing world.
- **Delete old organs.** Rejected: it loses skills and identity.
- **Replace without archive.** Rejected: the soma cannot return to a compatible vivarium.

## Consequences

The memory needs the organ archive. The procedural layer's compilation and decompilation are part of the lifecycle. The repair loop uses the lifecycle.

## Implementation notes

Archive, do not delete. The archived cortex can be restored when the soma returns to a compatible vivarium. Every lifecycle transition is logged.

## Revisit when

The archive becomes unmanageable, or restoration fails.

## Related decisions

[0011](0011-soma-vivarium-world-ontology.md), [0012](0012-compatibility-boundary-and-repair-loop.md), [0006](0006-procedural-layer.md)

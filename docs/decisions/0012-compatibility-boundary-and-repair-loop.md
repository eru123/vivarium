# 0012: The compatibility boundary and repair loop

- **ID:** 0012
- **Date:** 2026-12-04T00:35:50+08:00
- **Status:** Accepted
- **Scope:** cortex-world interface, self-repair
- **Deciders:** Jericho Aquino (project owner)
- **References:** [repair-loop.md](../repair-loop.md), [ontology.md](../ontology.md)

## Context

A cortex is built for a world. If the world does not match the cortex's assumptions, the cortex produces errors. A cortex built for Windows on a Linux world is incompatible. The soma must detect and repair this.

## Decision

The compatibility boundary is the interface between a cortex and the world. It is discovered by the soma through probing, not declared by the vivarium.

The repair loop:

1. Detect.
2. Diagnose.
3. Isolate.
4. Replace.
5. Test.
6. Learn.

The organ lifecycle: create, activate, archive, restore, replace.

## Rationale

A fixed set of organs cannot survive a changing world. Repair is the condition of persistence. The archive preserves the old organs and their skills, so the soma can return to a compatible vivarium later.

## Alternatives considered

- **Fail and stop.** Rejected: the soma would die on every mismatch.
- **Human intervention only.** Rejected: the soma should repair itself.
- **Ignore errors.** Rejected: incompatible cortexes produce bad behavior.

## Consequences

The homeostat becomes the repair supervisor. The memory needs the organ archive. The repair loop must be auditable. The repair loop must not become an unaccountable power.

## Implementation notes

Every isolation, replacement, and restoration is logged. Archive, do not delete. The repair loop must converge.

## Revisit when

The repair loop cannot converge, or the archive becomes unmanageable.

## Related decisions

[0011](0011-soma-vivarium-world-ontology.md), [0006](0006-procedural-layer.md)

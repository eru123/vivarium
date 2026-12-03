# 0013: The discovery model and dual-mode exploration

- **ID:** 0013
- **Date:** 2026-12-04T00:35:50+08:00
- **Status:** Accepted
- **Scope:** exploration, discovery, safety
- **Deciders:** Jericho Aquino (project owner)
- **References:** [exploration-policy.md](../exploration-policy.md), [theory.md](../theory.md)

## Context

The vivarium cannot declare what the world can do. The soma must discover it. Exploration must balance repair and curiosity without destroying the soma or its world.

## Decision

The soma probes the world and builds a model of its affordances.

Exploration has two modes:

- **Need-driven.** When a cortex fails or a drive is unmet, the soma explores to fix the problem. It takes priority.
- **Curiosity-driven.** When nothing is wrong, the soma explores to discover unknown things.

Both modes are bounded by a hard safety constraint: do not destroy the soma's body or the world.

## Rationale

The world is too varied to declare in advance. Pure need is reactive. Pure curiosity is reckless. The dual mode balances repair and discovery.

## Alternatives considered

- **Declared manifest.** Rejected: the vivarium cannot declare the world's capabilities.
- **Pure curiosity.** Rejected: it can destroy the soma or the world.
- **Pure need.** Rejected: it never discovers new capabilities.

## Consequences

The homeostat needs a curiosity drive. The action contract needs a safety barrier. The memory needs a discovery record. The exploration policy must be explicit.

## Implementation notes

Curiosity probes with reversible, low-cost actions first. Need overrides curiosity. The safety barrier applies to every cortex.

## Revisit when

The soma cannot discover affordances, or cannot explore safely.

## Related decisions

[0011](0011-soma-vivarium-world-ontology.md), [0012](0012-compatibility-boundary-and-repair-loop.md), [0004](0004-trigger-policy.md)

# 0004: Heartbeat plus interrupts

- **ID:** 0004
- **Date:** 2026-12-03T18:23:45+08:00
- **Status:** Accepted
- **Scope:** slow loop trigger
- **Deciders:** Jericho Aquino (project owner)
- **References:** [trigger-policy.md](../trigger-policy.md)

## Context

The original sketch described the slow loop as both "every N ticks" and "on threshold". Those behave differently. Polling wastes calls. Pure interrupts starve deliberation.

## Decision

A hybrid trigger policy. A heartbeat provides a minimum deliberation interval. Interrupts fire on drive thresholds, salient surprise, conflict, and routine failure. Hysteresis and refractory periods prevent oscillation. A salience gate filters noise. A call budget bounds cost.

## Rationale

Keeps the creature reflective without making it wasteful. Hysteresis prevents bang-bang cycling. The salience gate keeps the cortex from being spammed by filesystem noise.

## Alternatives considered

- Fixed periodic polling. Predictable but wasteful.
- Pure interrupts. Cheap but starves reflection.
- Manual triggers only. Not a creature.

## Consequences

Needs a salience gate, budget accounting, and trigger logging. The gate is load-bearing; the predictor can stay dumb.

## Implementation notes

v1 uses a heartbeat plus one interrupt. Add hysteresis and refractory periods when oscillation appears.

## Revisit when

Oscillation or deliberation starvation is observed.

## Related decisions

[0002](0002-two-clock-architecture.md), [0005](0005-memory-architecture.md)

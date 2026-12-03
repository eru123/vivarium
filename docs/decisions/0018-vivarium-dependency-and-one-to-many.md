# 0018: The vivarium dependency and the one-to-many relationship

- **ID:** 0018
- **Date:** 2026-12-04T01:35:00+08:00
- **Status:** Superseded by 0025
- **Scope:** soma lifecycle, vivarium relationship
- **Deciders:** Jericho Aquino (project owner)
- **References:** [process-model.md](../process-model.md), [ontology.md](../ontology.md)

This record is superseded by [0025](0025-wake-up-and-busy-exemption-lifecycle.md). The vivarium dependency and the one-to-many relationship remain in force. Only the termination rule changes: the soma now survives a vivarium crash if it has work in progress.

## Context

The soma can run independently as a process, but it needs a vivarium to have a purpose. A single soma can serve multiple vivariums. A soma without a vivarium has no purpose and should not keep running.

## Decision

- A soma exists only while it has at least one vivarium.
- When the last vivarium disconnects, the soma saves its state to the data home and terminates.
- A single soma can serve multiple vivariums. The shared state keeps a per-vivarium namespace so the cortexes do not mix data between apps.
- The data home is the persistent artifact. The soma process is ephemeral.

## Rationale

A soma without a vivarium has no purpose and consumes resources. Killing it keeps the system honest: the soma is a purpose-bound organism, not a background service. The one-to-many relationship lets one ops team serve multiple apps. The data home preserves the soma's state across respawns.

## Alternatives considered

- **Idle soma.** Rejected: no purpose, wasted resources, risk of orphaned processes.
- **One soma per vivarium.** Rejected: the project allows one soma to serve multiple vivariums.
- **Soma as a permanent service.** Rejected: it should die when it has no purpose.

## Consequences

The data home is the unit of persistence. The soma process is the unit of runtime. The shared state needs a per-vivarium namespace. The homeostat needs to manage the aggregate load across vivariums. The boot sequence is: vivarium connects, soma spawns, data home loads. The terminate sequence is: last vivarium disconnects, soma saves, soma exits.

## Implementation notes

The soma saves on the last disconnect. The data home is portable. The per-vivarium namespace prevents data mixing. The soma must not run without a vivarium.

## Revisit when

The one-to-many relationship causes conflicts that cannot be partitioned, or the save-on-exit loses state.

## Related decisions

[0011](0011-soma-vivarium-world-ontology.md), [0016](0016-shared-soma-integration-layer.md), [0017](0017-process-model.md)

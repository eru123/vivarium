# 0017: The process model

- **ID:** 0017
- **Date:** 2026-12-04T01:35:00+08:00
- **Status:** Accepted
- **Scope:** process architecture, deployment
- **Deciders:** Jericho Aquino (project owner)
- **References:** [process-model.md](../process-model.md), [ontology.md](../ontology.md)

## Context

The soma needs a process model that supports embedding in an existing app and running standalone. The cortexes need a lifecycle and a parent.

## Decision

- The soma is the main process for all cortexes.
- Cortexes can be child processes or threads of the soma. The parent of a cortex process is the soma.
- The vivarium can be the parent of the soma (embedded mode), or the soma can run independently (standalone mode).
- The soma owns its cortexes and its data home.

## Rationale

The soma is the unit of deployment, recovery, and portability. The parent/child model makes the lifecycle explicit. The two deployment modes support both embedded apps and standalone services. The data home makes the soma plug and play.

## Alternatives considered

- **Cortexes as independent processes with no parent.** Rejected: no lifecycle control, no recovery.
- **Soma as a library inside the vivarium.** Rejected: no process isolation, no standalone mode.
- **Soma as a monolithic process with no child cortexes.** Rejected: no fault isolation, no organ lifecycle.

## Consequences

The SDK must support local IPC and network transports. The soma must handle child process crashes. The data home must be owned by the soma. The vivarium can host the soma or connect to it.

## Implementation notes

The soma is the parent; the cortexes are children. The vivarium is the optional grandparent. The homeostat is inside the soma.

## Revisit when

The process model fails to support a deployment mode.

## Related decisions

[0011](0011-soma-vivarium-world-ontology.md), [0015](0015-six-phase-task-model.md), [0016](0016-shared-soma-integration-layer.md)

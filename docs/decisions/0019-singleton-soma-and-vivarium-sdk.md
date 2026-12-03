# 0019: The singleton soma and the vivarium SDK

- **ID:** 0019
- **Date:** 2026-12-04T02:00:00+08:00
- **Status:** Accepted
- **Scope:** deployment, integration
- **Deciders:** Jericho Aquino (project owner)
- **References:** [architecture.md](../architecture.md), [process-model.md](../process-model.md)

## Context

The project needs a deployment model where one soma serves many apps. The soma should be a singular independent process, and any app should be able to implement the vivarium SDK to talk to it.

## Decision

- One soma per user or machine. The soma is an independent local service.
- Any app can implement the vivarium SDK to talk to the soma.
- The soma is the server; the vivariums are clients.
- The one-to-many relationship is the default: one soma, many vivariums.
- The soma is purpose-bound: it runs only while at least one vivarium is connected.

## Rationale

One soma per app would duplicate the organism and fragment the memory. A singleton soma keeps the memory, skills, and cortexes in one place. The SDK makes the vivarium easy to integrate.

## Alternatives considered

- **One soma per vivarium.** Rejected: fragmented memory, duplicated cortexes.
- **Soma as a library inside the vivarium.** Rejected: no independent process, no shared memory.
- **Soma as a network service.** Rejected: no open port, local-only.

## Consequences

The soma must support multiple vivariums with a per-vivarium namespace. The SDK must be the single integration surface. The soma must run as a local service. The soma must handle vivarium connect and disconnect.

## Implementation notes

The soma listens on a local socket. The vivariums connect through the SDK. The soma is purpose-bound: it runs only while at least one vivarium is connected, and it saves and terminates when the last vivarium disconnects.

## Revisit when

The singleton soma becomes a bottleneck or a single point of failure.

## Related decisions

[0011](0011-soma-vivarium-world-ontology.md), [0017](0017-process-model.md), [0018](0018-vivarium-dependency-and-one-to-many.md)

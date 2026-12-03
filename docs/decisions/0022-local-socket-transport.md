# 0022: The local socket transport, no open port

- **ID:** 0022
- **Date:** 2026-12-04T02:00:00+08:00
- **Status:** Accepted
- **Scope:** transport, security
- **Deciders:** Jericho Aquino (project owner)
- **References:** [architecture.md](../architecture.md), [process-model.md](../process-model.md)

## Context

The vivarium, soma, and cortexes must communicate. The soma must not expose a network port.

## Decision

- The transport is local socket programming: Unix domain sockets on macOS and Linux, named pipes on Windows.
- No TCP port. No network exposure.
- The SDK abstracts the transport.

## Rationale

Local sockets are fast, secure, and portable enough. No open port means the soma is not a network service; it is a local organism. The SDK abstracts the difference between Unix sockets and named pipes.

## Alternatives considered

- **TCP on localhost.** Rejected: open port, security risk.
- **HTTP API.** Rejected: open port, network exposure.
- **Shared memory.** Rejected: complex, less portable.
- **Message queue.** Rejected: extra dependency, another service to run.

## Consequences

The SDK must support Unix sockets and named pipes. The soma must listen on the local socket. The cortexes must communicate through local sockets or pipes. The transport is local-only.

## Implementation notes

- Unix domain socket: `~/.soma-d/soma.sock`.
- Named pipe on Windows: `\\.\pipe\soma`.
- The SDK chooses the transport based on the platform.

## Revisit when

The local socket becomes a bottleneck, or a remote vivarium is needed.

## Related decisions

[0019](0019-singleton-soma-and-vivarium-sdk.md), [0021](0021-language-split-js-sdk-python-soma.md)

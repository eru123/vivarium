# 0026: The local NDJSON protocol and the first methods

- **ID:** 0026
- **Date:** 2026-12-04T02:50:00+08:00
- **Status:** Accepted
- **Scope:** SDK, soma, protocol
- **Deciders:** Jericho Aquino (project owner)
- **References:** [architecture.md](../architecture.md), [process-model.md](../process-model.md)

## Context

The SDK and the soma need a contract. The transport is a local socket. The protocol must be simple, language-neutral, and easy to debug.

## Decision

- The protocol is newline-delimited JSON (NDJSON) over the local socket.
- A request is `{ "id", "type": "request", "method", "payload" }`.
- A response is `{ "id", "type": "response", "ok", "result" }` or `{ "id", "type": "response", "ok": false, "error" }`.
- An event is `{ "type": "event", "event", "payload" }`.
- The first methods are `wake`, `discover`, `ping`, `status`, `echo`, `task`, and `stop`.
- The SDK connects to the socket; if the socket is not available, it spawns the soma with `serve` and waits for the socket.

## Rationale

NDJSON is easy to read, easy to debug, and supported by every language. The request and response shape is familiar. The `wake` method makes the wake-up call explicit. The `task` method tests the busy exemption. The `stop` method is the force stop.

## Alternatives considered

- **JSON-RPC 2.0.** Rejected: more ceremony than needed for the first slice.
- **MessagePack.** Rejected: binary, harder to debug.
- **HTTP.** Rejected: open port, network exposure.

## Consequences

The protocol is line-based, so each message must fit in a line. The soma must handle partial reads and invalid JSON. The SDK must buffer and split on newlines. The first methods are a minimal surface; more will be added.

## Implementation notes

- The soma uses `socket.AF_UNIX` on macOS and Linux and a named pipe on Windows.
- The soma uses a `src` layout: `soma/src/soma`.
- The wrappers use `python -P` to avoid the outer `soma/` folder shadowing the package.
- The SDK uses `net.createConnection` and buffers on `\n`.
- The SDK spawns the soma with `detached: true` and `unref()`.

## Revisit when

The protocol needs streaming, binary payloads, or authentication.

## Related decisions

[0019](0019-singleton-soma-and-vivarium-sdk.md), [0021](0021-language-split-js-sdk-python-soma.md), [0022](0022-local-socket-transport.md)

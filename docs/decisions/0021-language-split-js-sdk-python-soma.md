# 0021: The language split: JS SDK, Python soma and cortexes

- **ID:** 0021
- **Date:** 2026-12-04T02:00:00+08:00
- **Status:** Accepted
- **Scope:** languages, toolchain
- **Deciders:** Jericho Aquino (project owner)
- **References:** [architecture.md](../architecture.md)

## Context

The SDK must be easy to integrate into most projects. The soma and cortexes must be able to engineer themselves.

## Decision

- The vivarium SDK is written in JavaScript or TypeScript, published as `vivarium`.
- The soma and cortexes are written in Python.
- The soma can generate and load Python cortexes.

## Rationale

JavaScript is the most portable language for app integration: Node.js, web, Electron, mobile. Python is the best language for self-engineering: dynamic imports, code generation, subprocess management, and a rich ecosystem for data and machine learning.

## Alternatives considered

- **Python SDK.** Rejected: less portable to web and mobile.
- **Rust soma.** Rejected: slower iteration for self-engineering.
- **JavaScript soma.** Rejected: weaker ecosystem for data, machine learning, and self-engineering.

## Consequences

The SDK must be maintained in JavaScript. The soma must be maintained in Python. The two must communicate through a language-neutral protocol: the local socket. The cortexes must be Python modules. The soma must manage Python dependencies.

## Implementation notes

The SDK is `vivarium` on npm. The soma is a Python package. The cortexes are Python modules with a manifest. The soma uses virtual environments and pip for cortex dependencies.

## Revisit when

The language split becomes a bottleneck.

## Related decisions

[0019](0019-singleton-soma-and-vivarium-sdk.md), [0022](0022-local-socket-transport.md)

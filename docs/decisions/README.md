# Architecture Decision Records

- **Status:** Active
- **Last updated:** 2026-12-03

This directory holds the project's architecture decision records (ADRs). Each record captures one significant technical decision: the context, the decision, the rationale, the alternatives, the consequences, and the conditions for revisiting it.

## How to use

- Check the index below before making a significant technical change.
- Read only the records relevant to the current task.
- Follow accepted decisions and their documented constraints.
- If a change conflicts with an accepted decision, report the conflict before proceeding.
- Create a record for significant technical changes. Do not record routine fixes, formatting, minor refactors, or ordinary implementation details.
- Update the record and this index as part of the change.
- Never mark a decision Accepted without explicit approval or documented evidence.
- Never invent historical rationale, alternatives, approvals, or references.
- When replacing a decision, create a new record, mark the old one Superseded, and link them. Do not rewrite history.

## Statuses

- **Proposed:** under consideration, not yet approved.
- **Accepted:** approved and in force.
- **Rejected:** considered and not adopted.
- **Deprecated:** no longer relevant, but kept for history.
- **Superseded:** replaced by a later decision. The new record links back.

## Naming

One file per decision:

```
NNNN-descriptive-decision-title.md
```

`NNNN` is a zero-padded sequence number. The title is lowercase kebab-case.

## Index

Newest first.

| ID | Title | Scope | Status | Link |
|---|---|---|---|---|
| 0027 | The first cortex set | cortexes, daily tasks | Accepted | [0027-first-cortex-set.md](0027-first-cortex-set.md) |
| 0026 | The local NDJSON protocol and the first methods | SDK, soma, protocol | Accepted | [0026-local-ndjson-protocol-and-first-methods.md](0026-local-ndjson-protocol-and-first-methods.md) |
| 0025 | The wake-up and busy-exemption lifecycle | soma lifecycle | Accepted | [0025-wake-up-and-busy-exemption-lifecycle.md](0025-wake-up-and-busy-exemption-lifecycle.md) |
| 0024 | The model provider configuration | model configuration | Accepted | [0024-model-provider-configuration.md](0024-model-provider-configuration.md) |
| 0023 | The installer and the self-contained Python | installation, distribution | Accepted | [0023-installer-and-self-contained-python.md](0023-installer-and-self-contained-python.md) |
| 0022 | The local socket transport, no open port | transport, security | Accepted | [0022-local-socket-transport.md](0022-local-socket-transport.md) |
| 0021 | The language split: JS SDK, Python soma and cortexes | languages, toolchain | Accepted | [0021-language-split-js-sdk-python-soma.md](0021-language-split-js-sdk-python-soma.md) |
| 0020 | The ~/.soma-d data home and the git-backed state | data home, persistence | Accepted | [0020-soma-d-data-home-and-git-backed-state.md](0020-soma-d-data-home-and-git-backed-state.md) |
| 0019 | The singleton soma and the vivarium SDK | deployment, integration | Accepted | [0019-singleton-soma-and-vivarium-sdk.md](0019-singleton-soma-and-vivarium-sdk.md) |
| 0018 | The vivarium dependency and the one-to-many relationship | soma lifecycle | Superseded by 0025 | [0018-vivarium-dependency-and-one-to-many.md](0018-vivarium-dependency-and-one-to-many.md) |
| 0017 | The process model | process architecture, deployment | Accepted | [0017-process-model.md](0017-process-model.md) |
| 0016 | The shared soma as the integration layer | soma integration | Accepted | [0016-shared-soma-integration-layer.md](0016-shared-soma-integration-layer.md) |
| 0015 | The six-phase task model | task execution | Accepted | [0015-six-phase-task-model.md](0015-six-phase-task-model.md) |
| 0014 | The organ lifecycle | cortex lifecycle | Accepted | [0014-organ-lifecycle.md](0014-organ-lifecycle.md) |
| 0013 | The discovery model and dual-mode exploration | exploration | Accepted | [0013-discovery-model-and-dual-mode-exploration.md](0013-discovery-model-and-dual-mode-exploration.md) |
| 0012 | The compatibility boundary and repair loop | cortex-world interface | Accepted | [0012-compatibility-boundary-and-repair-loop.md](0012-compatibility-boundary-and-repair-loop.md) |
| 0011 | The soma-vivarium-world ontology | whole project | Accepted | [0011-soma-vivarium-world-ontology.md](0011-soma-vivarium-world-ontology.md) |
| 0010 | Architecture Decision Record system | decision logging | Accepted | [0010-adr-system.md](0010-adr-system.md) |
| 0009 | Binding contract and documentation rules | governance | Accepted | [0009-documentation-contract.md](0009-documentation-contract.md) |
| 0008 | Vivarium and SOMA naming | vocabulary | Accepted | [0008-naming-and-vocabulary.md](0008-naming-and-vocabulary.md) |
| 0007 | Virtual pet on a real machine | embodiment | Accepted | [0007-embodiment-virtual-pet.md](0007-embodiment-virtual-pet.md) |
| 0006 | Reflexes, instincts, and procedural compilation | learning | Accepted | [0006-procedural-layer.md](0006-procedural-layer.md) |
| 0005 | Episodic, semantic, and procedural memory | memory | Accepted | [0005-memory-architecture.md](0005-memory-architecture.md) |
| 0004 | Heartbeat plus interrupts | trigger policy | Accepted | [0004-trigger-policy.md](0004-trigger-policy.md) |
| 0003 | Explicit, typed, versioned action contract | interface | Accepted | [0003-action-contract.md](0003-action-contract.md) |
| 0002 | Two-clock architecture | architecture | Accepted | [0002-two-clock-architecture.md](0002-two-clock-architecture.md) |
| 0001 | The LLM is an organ, not the creature | core model | Accepted | [0001-llm-as-organ.md](0001-llm-as-organ.md) |

## History

This directory replaces the single-file `docs/decisions.md` log. The old log recorded document actions. This directory records architectural decisions. The document-action log is retired; the ADR index is now the record of technical decisions.

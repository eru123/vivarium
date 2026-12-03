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

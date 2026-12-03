# 0009: Binding contract and documentation rules

- **ID:** 0009
- **Date:** 2026-12-03T20:31:03+08:00
- **Status:** Accepted
- **Scope:** governance
- **Deciders:** Jericho Aquino (project owner)
- **References:** [AGENTS.md](../../AGENTS.md), [writing-style.md](../writing-style.md)

## Context

The project needed binding rules that outlive conversations. It also needed a knowledge base that records what was decided, why, where it applies, and when.

## Decision

A binding contract in AGENTS.md with ten non-negotiables, updatable rules, an amendment process, documentation rules, and a writing style. The contract lives at the repository root. CLAUDE.md points to it.

## Rationale

Protects the design and the honesty. Keeps the knowledge base coherent. Makes the writing standard enforceable.

## Alternatives considered

- No contract. Decisions drift with conversations.
- README only. Too easy to overwrite.
- External wiki. Separates the record from the code.

## Consequences

Requires version bumps, decision records, and the sweep rule. The contract version is 1.4.0 at the time of this record.

## Implementation notes

Read AGENTS.md before contributing. Follow the writing style. Record significant decisions.

## Revisit when

A non-negotiable changes.

## Related decisions

[0001](0001-llm-as-organ.md), [0010](0010-adr-system.md)

# 0010: Architecture Decision Record system

- **ID:** 0010
- **Date:** 2026-12-03T21:48:11+08:00
- **Status:** Accepted
- **Scope:** decision logging
- **Deciders:** Jericho Aquino (project owner)
- **References:** [AGENTS.md](../../AGENTS.md), [README.md](README.md), [TEMPLATE.md](TEMPLATE.md)

## Context

The project needs a lightweight, searchable record of technical decisions for developers and AI agents. The earlier single-file log recorded document actions, not architectural decisions, and did not scale.

## Decision

An ADR system in docs/decisions/. One Markdown file per decision, named NNNN-descriptive-title.md. A README index lists ID, title, scope, status, and link, newest first. A TEMPLATE.md defines the fields. Statuses are Proposed, Accepted, Rejected, Deprecated, and Superseded. Replacements create a new record and mark the old one Superseded.

## Rationale

Searchable, maintainable, and does not require loading every record into context. Preserves history. Keeps the record close to the code.

## Alternatives considered

- Single log file. Hard to search and link.
- External tooling. Overhead and dependencies.
- No records. Rationale is lost.

## Consequences

Requires index maintenance and status discipline. The old docs/decisions.md is retired. Document-action logging is replaced by decision recording.

## Implementation notes

Check the index before significant changes. Create records for significant changes. Never mark Accepted without approval or evidence. Never invent rationale. Preserve existing decisions when replacing them. This change also updated AGENTS.md and the documentation index.

## Revisit when

The record count or structure outgrows the simple index.

## Related decisions

[0009](0009-documentation-contract.md)

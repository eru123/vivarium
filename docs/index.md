# Project Vivarium: Documentation Index

- **Status:** Research. No implementation.
- **Last updated:** 2026-12-03

> The LLM must not be the creature. It must be an organ inside a creature that runs without it.

Start here. This index lists every research document in the project, grouped by purpose, with reading orders for different audiences.

## Governance

| Document | Status | Covers |
|---|---|---|
| [AGENTS.md](../AGENTS.md) | Active, v1.4.0 | Binding rules: non-negotiables, updatable rules, amendment process, documentation workflow |
| [decisions/](decisions/) | Active | Architecture Decision Records: index, template, one file per decision |

Read the contract before contributing. It defines what the project is and what it refuses to become.

## Start here

1. [overview.md](overview.md): the project in one page. The problem, the one rule, the research questions, and current status.
2. [the-idea.md](the-idea.md): the central claim and what follows from it.
3. [principles.md](principles.md): the twelve design rules and the failure each prevents.
4. [architecture.md](architecture.md): the two-clock model, its data flow, and staleness handling.

## Core

| Document | Status | Covers |
|---|---|---|
| [overview.md](overview.md) | Research | Project summary, research questions, status |
| [the-idea.md](the-idea.md) | Core claim | The LLM-as-organ claim, its lineage, what would falsify it |
| [principles.md](principles.md) | Living document | Design principles with rationale and prevented failures |
| [architecture.md](architecture.md) | Design sketch | Fast loop, slow loop, three-tier extension, versioning |

## Interface and control

| Document | Status | Covers |
|---|---|---|
| [action-contract.md](action-contract.md) | #1 priority | Typed primitives, preconditions, TTL, preemption, validation |
| [trigger-policy.md](trigger-policy.md) | Design sketch | Heartbeat + interrupts, hysteresis, salience gate, call budget |
| [arbitration.md](arbitration.md) | Design sketch | Reflex > instinct > cortex, vetoes, audit logging |

## Memory and learning

| Document | Status | Covers |
|---|---|---|
| [memory.md](memory.md) | Design sketch | Episodic, semantic, procedural memory; consolidation; the moment |
| [procedural-layer.md](procedural-layer.md) | v1/v2 split | Reflexes, instincts, muscle memory, compilation/decompilation |

## Design decisions

| Document | Status | Covers |
|---|---|---|
| [embodiment.md](embodiment.md) | Chosen direction | Virtual pet on a real machine; enclosure as permission boundary |
| [failure-semantics.md](failure-semantics.md) | Design sketch | vivarium crashed / soma died / cortex timed out |
| [naming.md](naming.md) | Settled | The naming test, candidates, and the Vivarium/SOMA choice |

## Research record

| Document | Status | Covers |
|---|---|---|
| [design-rationale.md](design-rationale.md) | Research log | The thought process: original sketch, critique, scorecard, resolutions |
| [related-work.md](related-work.md) | Literature review | Subsumption, game AI, LLM agents, predictive processing, habits, ALife |
| [evidence.md](evidence.md) | Honest mapping | Claim-by-claim status: established / speculative / testable |
| [open-questions.md](open-questions.md) | Unresolved | The blocking question and unresolved sub-questions |

## Reference

| Document | Status | Covers |
|---|---|---|
| [writing-style.md](writing-style.md) | Living document | Writing and communication standards, including commit messages |
| [references.md](references.md) | Working bibliography | Real works only, no fabricated citations |
| [glossary.md](glossary.md) | Living document | Terms and definitions |

## Reading orders

**Five minutes:** overview → the-idea → principles.

**Reviewing the design:** overview → the-idea → principles → architecture → action-contract → trigger-policy → design-rationale → evidence.

**Checking the scholarship:** related-work → evidence → references.

**Deciding what to build:** open-questions → design-rationale → action-contract.

## Document conventions

- Filenames are lowercase kebab-case.
- Each document opens with a **Status** line: *Core claim*, *Design sketch*, *Research log*, *Chosen direction*, *Unresolved*.
- Citations are author-year inline, with full entries in [references.md](references.md).
- Speculative claims are labeled as such; see [evidence.md](evidence.md) for the full mapping.
- Writing follows [writing-style.md](writing-style.md).
- Significant technical decisions are recorded in [decisions/](decisions/).

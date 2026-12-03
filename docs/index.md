# Project Vivarium: Documentation Index

- **Status:** Research. No implementation.
- **Last updated:** 2026-12-04

> The soma is the life. The vivarium is the body. The world is the platform. The homeostat is the wisdom.

Start here. This index lists every research document in the project, grouped by purpose, with reading orders for different audiences.

## Governance

| Document | Status | Covers |
|---|---|---|
| [AGENTS.md](../AGENTS.md) | Active, v1.8.0 | Binding rules: non-negotiables, updatable rules, amendment process, documentation workflow |
| [decisions/](decisions/) | Active | Architecture Decision Records: index, template, one file per decision |

Read the contract before contributing. It defines what the project is and what it refuses to become.

## Start here

1. [theory.md](theory.md): the central theory. The soma, the vivarium, the world, the homeostat.
2. [ontology.md](ontology.md): the five-part model and its relationships.
3. [task-model.md](task-model.md): the six phases of how the soma operates.
4. [exploration-policy.md](exploration-policy.md): need-driven and curiosity-driven exploration.
5. [open-questions.md](open-questions.md): what is still unresolved.

## Theory

| Document | Status | Covers |
|---|---|---|
| [theory.md](theory.md) | Active theory | The central claim, the five parts, the core claims, the falsification criteria |
| [ontology.md](ontology.md) | Active | Vivarium, soma, cortex, world, homeostat; compatibility boundary; organ lifecycle; shared soma |
| [process-model.md](process-model.md) | Active theory | The soma as main process, cortexes as children, embedded and standalone deployment, the SDK, the data home |
| [task-model.md](task-model.md) | Active theory | Wake up, stand up, localize, orient, plan, execute; the robot analogy; the desktop/server translation |
| [repair-loop.md](repair-loop.md) | Active theory | The compatibility boundary, detect-diagnose-isolate-replace-test-learn, the driver analogy |
| [exploration-policy.md](exploration-policy.md) | Active theory | Need-driven and curiosity-driven exploration, the safety constraint, the formalization |

## Core

| Document | Status | Covers |
|---|---|---|
| [overview.md](overview.md) | Research | Project summary, research questions, status |
| [the-idea.md](the-idea.md) | Core claim | The soma as the living unity, its lineage, what would falsify it |
| [principles.md](principles.md) | Living document | The fifteen design rules and the failure each prevents |
| [architecture.md](architecture.md) | Design sketch | The layering, the shared soma, the homeostat, the action contract, the technical design |

## Interface and control

| Document | Status | Covers |
|---|---|---|
| [action-contract.md](action-contract.md) | #1 priority | Typed primitives, preconditions, TTL, preemption, validation |
| [trigger-policy.md](trigger-policy.md) | Design sketch | Heartbeat + interrupts, hysteresis, salience gate, call budget |
| [arbitration.md](arbitration.md) | Design sketch | Cortex arbitration, vetoes, repair supervision, audit logging |

## Memory and learning

| Document | Status | Covers |
|---|---|---|
| [memory.md](memory.md) | Design sketch | Episodic, semantic, procedural memory; the organ archive; the shared state |
| [procedural-layer.md](procedural-layer.md) | v1/v2 split | Reflexes, instincts, muscle memory, the organ lifecycle |

## Design decisions

| Document | Status | Covers |
|---|---|---|
| [embodiment.md](embodiment.md) | Chosen direction | Vivarium as app, world as platform, desktop/server embodiment |
| [failure-semantics.md](failure-semantics.md) | Design sketch | Vivarium crashed, soma died, cortex failed, repair loop |
| [naming.md](naming.md) | Settled | The naming test, candidates, and the Vivarium/SOMA choice |

## Research record

| Document | Status | Covers |
|---|---|---|
| [design-rationale.md](design-rationale.md) | Research log | The thought process: original sketch, critique, scorecard, resolutions |
| [related-work.md](related-work.md) | Literature review | Subsumption, game AI, LLM agents, predictive processing, habits, ALife, developmental robotics, SLAM, global workspace, autonomic computing |
| [evidence.md](evidence.md) | Honest mapping | Claim-by-claim status: established / speculative / testable |
| [open-questions.md](open-questions.md) | Unresolved | Q1 answered; the remaining open questions |

## Reference

| Document | Status | Covers |
|---|---|---|
| [writing-style.md](writing-style.md) | Living document | Writing and communication standards, including commit messages |
| [installation.md](installation.md) | Active | The one-line install, the data home layout, the gitignore |
| [references.md](references.md) | Working bibliography | Real works only, no fabricated citations |
| [glossary.md](glossary.md) | Living document | Terms and definitions |

## Reading orders

**Five minutes:** theory → ontology → task-model.

**Reviewing the design:** theory → ontology → task-model → architecture → action-contract → repair-loop → exploration-policy → evidence.

**Checking the scholarship:** related-work → evidence → references.

**Deciding what to build:** open-questions → task-model → architecture → action-contract.

## Document conventions

- Filenames are lowercase kebab-case.
- Each document opens with a **Status** line: *Core claim*, *Design sketch*, *Research log*, *Chosen direction*, *Unresolved*, *Active theory*.
- Citations are author-year inline, with full entries in [references.md](references.md).
- Speculative claims are labeled as such; see [evidence.md](evidence.md) for the full mapping.
- Writing follows [writing-style.md](writing-style.md).
- Significant technical decisions are recorded in [decisions/](decisions/).

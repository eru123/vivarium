# Project Vivarium

**Status:** Pure research. No implementation.

> The LLM must not be the creature. It must be an organ inside a creature that runs without it.

Project Vivarium is a research project on **process-owned continuity** for LLM-based creatures. The central claim is that a language model should be a swappable organ inside a persistent process, not the process itself. The project asks what architecture follows from that claim, what it would take to build it, and what evidence supports or threatens it.

## The one rule

**The LLM must not be the creature. It must be an organ inside a creature that runs without it.**

Everything in this repository is an attempt to take that sentence seriously.

## The architecture in one breath

A fast loop (≈10 Hz, no LLM) owns the body: homeostasis, world interaction, prediction error, and episodic memory. A slow loop (LLM, event-triggered) owns deliberation: it receives a versioned snapshot of "the moment," returns an intention, and the fast loop translates that into an action queue. The creature keeps living between calls; the cortex is consulted, not in charge of the pulse.

## Documentation

| Document | What it covers |
|---|---|
| [docs/overview.md](docs/overview.md) | Project summary, research questions, status |
| [docs/the-idea.md](docs/the-idea.md) | The central claim and its consequences |
| [docs/principles.md](docs/principles.md) | Design principles and their rationale |
| [docs/architecture.md](docs/architecture.md) | The two-clock model and its data flow |
| [docs/action-contract.md](docs/action-contract.md) | The interface between deliberation and execution |
| [docs/trigger-policy.md](docs/trigger-policy.md) | When the cortex is consulted |
| [docs/memory.md](docs/memory.md) | Episodic, semantic, and procedural memory |
| [docs/procedural-layer.md](docs/procedural-layer.md) | Reflexes, instincts, and compiled skill |
| [docs/arbitration.md](docs/arbitration.md) | Vetoes, preemption, and audit |
| [docs/embodiment.md](docs/embodiment.md) | Why a virtual pet on a real machine |
| [docs/failure-semantics.md](docs/failure-semantics.md) | Three names, three failure domains |
| [docs/naming.md](docs/naming.md) | The naming test and the choice of Vivarium/SOMA |
| [docs/design-rationale.md](docs/design-rationale.md) | The thought process: critique, scorecard, resolutions |
| [docs/related-work.md](docs/related-work.md) | Adjacent systems and what they miss |
| [docs/evidence.md](docs/evidence.md) | Claim-by-claim evidence base |
| [docs/open-questions.md](docs/open-questions.md) | Unresolved design decisions |
| [docs/references.md](docs/references.md) | Bibliography |
| [docs/glossary.md](docs/glossary.md) | Terms |

## Suggested reading order

1. [overview.md](docs/overview.md)
2. [the-idea.md](docs/the-idea.md)
3. [principles.md](docs/principles.md)
4. [architecture.md](docs/architecture.md)
5. [design-rationale.md](docs/design-rationale.md)
6. [evidence.md](docs/evidence.md)
7. [open-questions.md](docs/open-questions.md)

## Naming

- **vivarium** — the app, the enclosure, the thing you run.
- **soma** — the persistent process inside it, the creature.
- **cortex** — the LLM organ, hot-swappable.
- **world** — the environment the creature acts on.
- **homeostat** — the drives, no LLM.
- **episodic / consolidation** — memory.

See [docs/naming.md](docs/naming.md).

## Scope

This is a research project. There is no code, no product, and no claim that the architecture works. The documents distinguish established results from engineering hypotheses and testable predictions. See [docs/evidence.md](docs/evidence.md) for that mapping and [docs/open-questions.md](docs/open-questions.md) for what remains unresolved.

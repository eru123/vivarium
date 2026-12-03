# Project Vivarium

**Status:** Pure research. No implementation.

> The LLM must not be the creature. It must be an organ inside a creature that runs without it.

Project Vivarium is a research project on **process-owned continuity** for LLM-based creatures. The central claim is that a language model should be a swappable organ inside a persistent process, not the process itself. The project asks what architecture follows from that claim, what it would take to build it, and what evidence supports or threatens it.

## The architecture in one breath

A fast loop (≈10 Hz, no LLM) owns the body: homeostasis, world interaction, prediction error, and episodic memory. A slow loop (LLM, event-triggered) owns deliberation: it receives a versioned snapshot of "the moment," returns an intention, and the fast loop translates that into an action queue. The creature keeps living between calls; the cortex is consulted, not in charge of the pulse.

## Documentation

**Start at [docs/index.md](docs/index.md)**: the table of contents, grouped by purpose, with reading orders for different audiences.

**Binding rules:** [docs/contract.md](docs/contract.md): non-negotiables, updatable rules, and the amendment process.

## Naming

- **vivarium**: the app, the enclosure, the thing you run.
- **soma**: the persistent process inside it, the creature.
- **cortex**: the LLM organ, hot-swappable.
- **world**: the environment the creature acts on.
- **homeostat**: the drives, no LLM.

See [docs/naming.md](docs/naming.md).

## Scope

This is a research project. There is no code, no product, and no claim that the architecture works. The documents distinguish established results from engineering hypotheses and testable predictions. See [docs/evidence.md](docs/evidence.md).

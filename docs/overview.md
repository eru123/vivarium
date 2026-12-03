# Project Vivarium: Overview

- **Status:** Research. No implementation.
- **Last updated:** 2026-12-03

## Summary

Project Vivarium explores a single architectural claim: a large language model should be an organ inside a persistent process, not the process itself. The process, not the model, carries the creature's continuity. From that claim follows a two-clock architecture: a fast loop that owns the body and a slow loop that owns deliberation, coupled by an explicit action contract and a versioned snapshot of the world.

## The problem

Current LLM agents typically make the model the center of the loop: the model is called, it emits an action, the environment responds, and the loop repeats. This makes the model the creature. It also makes the creature's continuity depend on the model's statelessness: every call is a new inference, and the "self" is whatever the prompt reconstructs. Latency, cost, and reliability are inherited from the model.

Vivarium asks the opposite question: what if the process is the creature and the model is a consulted organ? What survives between calls? What has to be engineered for the creature to keep living when the model is slow, expensive, swapped, or down?

## The one rule

> The LLM must not be the creature. It must be an organ inside a creature that runs without it.

## Research questions

1. **Continuity:** What state must the process carry for the creature to persist across model calls, model swaps, and failures?
2. **Character:** Can a creature express character without language, that is, in the fast loop alone?
3. **Interface:** What is the minimal robust contract between deliberation (LLM) and execution (fast loop)?
4. **Triggers:** When should the cortex be consulted, and what should trigger a call?
5. **Learning:** Can deliberate behavior be compiled into procedural skill, and does that reduce dependence on the cortex over time?
6. **Embodiment:** What is the right world for this creature, and what stakes are real?
7. **Failure:** How should the system distinguish infrastructure failure, creature death, and organ failure?

## What this is not

- It is not a chatbot with a cron job.
- It is not a claim of machine consciousness.
- It is not an implementation. The repository contains research notes, not code.
- It is not a product.

## How to read the repository

Start with [the-idea.md](the-idea.md) for the claim, [principles.md](principles.md) for the rules it generates, and [architecture.md](architecture.md) for the shape. [design-rationale.md](design-rationale.md) records the critique and the resolutions. [evidence.md](evidence.md) maps claims to literature; [open-questions.md](open-questions.md) records what is not settled.

## Status

- [x] Core claim articulated
- [x] Two-clock architecture sketched
- [x] Critique and scorecard recorded
- [x] Embodiment direction chosen
- [ ] Action contract specified to implementable detail
- [ ] Trigger policy specified to implementable detail
- [ ] Procedural learning mechanism designed
- [ ] Minimal vertical slice

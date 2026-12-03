# Project Vivarium: Overview

- **Status:** Research. No implementation.
- **Last updated:** 2026-12-04

## Summary

Project Vivarium is a research project on giving life to an AI by building an organism, not an agent. The soma is the life and the unity of the cortexes. The vivarium is the app that uses it. The world is the platform that shapes it. The homeostat is the self-regulating core that maintains stability, allocates the organs, repairs the soma, and explores by need and curiosity.

## The problem

Current LLM agents typically make the model the center of the loop: the model is called, it emits an action, the environment responds, and the loop repeats. This makes the model the creature. It also makes the creature's continuity depend on the model's statelessness: every call is a new inference, and the "self" is whatever the prompt reconstructs. Latency, cost, and reliability are inherited from the model.

Vivarium asks the opposite question: what if the soma is the creature and the model is one organ inside it? What survives between calls? What has to be engineered for the soma to keep living when one organ is slow, expensive, swapped, or missing?

## The one rule

> The soma is the life. The vivarium is the body. The world is the platform. The homeostat is the wisdom.

## Research questions

1. **Continuity:** What state must the soma carry to persist across cortex swaps, vivarium changes, and failures?
2. **Character:** Can a soma express character without a chat cortex?
3. **Interface:** What is the minimal robust contract between the cortexes and the soma and world?
4. **Triggers:** When should a cortex be consulted, and what should trigger a call?
5. **Discovery:** How does the soma discover the world's affordances without a declared spec?
6. **Repair:** How does the soma detect and replace an incompatible cortex?
7. **Exploration:** How does the soma balance need-driven and curiosity-driven exploration safely?
8. **Task model:** Does the six-phase model hold up in a desktop or server app?
9. **Failure:** How should the system distinguish vivarium failure, soma death, cortex failure, and cortex incompatibility?

## What this is not

- It is not a chat, an agent, or a composer.
- It is not a claim of machine consciousness.
- It is not an implementation. The repository contains research notes, not code.
- It is not a product.

## How to read the repository

Start with [theory.md](theory.md) for the central claim, [ontology.md](ontology.md) for the five-part model, and [task-model.md](task-model.md) for the six phases. [architecture.md](architecture.md) describes the implementation shape. [open-questions.md](open-questions.md) records what is not settled.

## Status

- [x] Core ontology defined
- [x] Central theory written
- [x] Task model written
- [x] Repair loop written
- [x] Exploration policy written
- [x] Q1 (observe or act) answered
- [ ] Shared state representation specified
- [ ] Cortex discovery mechanism designed
- [ ] Repair loop designed to implementable detail
- [ ] Minimal vertical slice

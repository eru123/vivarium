# 0011: The soma-vivarium-world ontology

- **ID:** 0011
- **Date:** 2026-12-04T00:35:50+08:00
- **Status:** Accepted
- **Scope:** whole project
- **Deciders:** Jericho Aquino (project owner)
- **References:** [ontology.md](../ontology.md), [theory.md](../theory.md)

## Context

The project's ontology was ambiguous. The vivarium was treated as the enclosure, the soma as a process, the cortex as a single LLM, the world as the environment, and the homeostat as the drives. The discussion on 2026-12-03 and 2026-12-04 clarified a five-part model.

## Decision

- **Vivarium:** the app, the container, the body. It uses the soma. It is dead without the soma.
- **Soma:** the life, the processor, the soul. It is the unity of the cortexes. It is portable, replaceable, and can come pre-made with personality, memory, experiences, and skills.
- **Cortex:** the organs inside the soma. Each is dedicated to a purpose. They can be heterogeneous. The LLM is one cortex among many.
- **World:** the platform, the environment. It defines what is possible and shapes the cortex, the soma, and the vivarium.
- **Homeostat:** the self-regulating core. It maintains stability, allocates the cortexes, provides muscle memory and fast judgment, runs the behind-the-back thinking, and repairs the soma.

## Rationale

The five-part model separates the app from the platform, the life from the body, and the organs from the organism. It makes the soma portable and the vivarium interchangeable. It makes the chat cortex optional. It gives the homeostat a central role.

## Alternatives considered

- **Vivarium as the platform.** Rejected: the world is the platform. The vivarium is the app that runs on the world.
- **Cortex as a single LLM.** Rejected: the cortexes are many and heterogeneous.
- **Soma as a single process with one organ.** Rejected: the soma is the unity of the cortexes.
- **Homeostat as the drives only.** Rejected: the homeostat also allocates, learns, and repairs.

## Consequences

The documentation needs a new theory, ontology, task model, repair loop, and exploration policy. The action contract becomes multi-cortex. The homeostat becomes the repair supervisor. The chat cortex is no longer the default.

## Implementation notes

Use the five terms consistently. The LLM is one cortex among many. The chat cortex is optional. The world is the platform, not the vivarium.

## Revisit when

The ontology fails to describe a real implementation.

## Related decisions

[0001](0001-llm-as-organ.md), [0002](0002-two-clock-architecture.md), [0007](0007-embodiment-virtual-pet.md), [0009](0009-documentation-contract.md)

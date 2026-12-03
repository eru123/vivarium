# 0001: The LLM is an organ, not the creature

- **ID:** 0001
- **Date:** 2026-12-03T18:23:45+08:00
- **Status:** Accepted
- **Scope:** whole project
- **Deciders:** Jericho Aquino (project owner)
- **References:** [the-idea.md](../the-idea.md), [principles.md](../principles.md)

## Context

Most LLM agents put the model at the center of the loop. The model is called, it emits an action, the environment responds, and the loop repeats. This makes the model the creature. The creature's continuity then depends on stateless model calls. Latency, cost, and reliability are inherited from the model.

## Decision

The LLM is an organ inside a persistent process, not the creature. The process carries continuity, identity, and state. The model is consulted for deliberation and can be swapped without killing the creature.

## Rationale

The organ framing routes around the model's limits. The creature's reaction time becomes the fast loop's tick, not the model's latency. Its memory lives in the process, not the context window. Its cost is bounded by the event rate, not the token count. The model becomes replaceable.

## Alternatives considered

- Model as the creature. Simpler, but inherits every model limitation and dies at every context boundary.
- Full autonomy with no process. Not viable with current models.
- Pure ALife with no LLM. Loses deliberation and language.

## Consequences

The project needs two clocks, an explicit action contract, versioned snapshots, and careful state engineering. The cortex is replaceable, which is the point.

## Implementation notes

State must live outside the model. Do not put identity in the prompt. If state can only live in the model's context, the architecture has failed.

## Revisit when

A model-driven loop with a persistent store achieves the same continuity, character, and cost profile with less complexity.

## Related decisions

[0002](0002-two-clock-architecture.md), [0003](0003-action-contract.md), [0006](0006-procedural-layer.md)

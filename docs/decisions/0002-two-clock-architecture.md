# 0002: Two-clock architecture

- **ID:** 0002
- **Date:** 2026-12-03T18:23:45+08:00
- **Status:** Accepted
- **Scope:** architecture
- **Deciders:** Jericho Aquino (project owner)
- **References:** [architecture.md](../architecture.md)

## Context

The creature must keep living between model calls. A single loop with the model in it couples reaction time to model latency and makes the model the creature.

## Decision

Two clocks. A fast loop (about 10 Hz, no LLM) owns the body: homeostasis, world interaction, prediction error, episodic memory. A slow loop (LLM, event-triggered) owns deliberation: it receives a versioned snapshot of the moment, returns an intention, and the fast loop translates it into an action queue.

## Rationale

Decouples reaction time from model latency. Bounds cost by event rate. Isolates failure: the organ can fail while the creature keeps living. Keeps the cortex replaceable.

## Alternatives considered

- Single loop with the model. Couples everything to latency and makes the model the creature.
- Full subsumption. Proven for fixed behaviors, but it had no deliberative organ or contract between layers.
- Event-sourced agent loop. Still centers the model.

## Consequences

Requires staleness handling, versioning, an action contract, and a trigger policy. Attribution becomes harder, so tracing is mandatory.

## Implementation notes

The fast loop never blocks on the slow loop. The slow loop never touches the world directly. Every intention is tagged to a world version.

## Revisit when

Model latency drops below the tick interval, or a single loop proves simpler without losing continuity.

## Related decisions

[0001](0001-llm-as-organ.md), [0003](0003-action-contract.md), [0004](0004-trigger-policy.md)

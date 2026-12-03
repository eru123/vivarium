# The Two-Clock Architecture

- **Status:** Design sketch. Not implemented.
- **Role:** Canonical design and spec record (AGENTS.md, section 8).

## Overview

The architecture has two clocks coupled by an explicit interface:

- **Fast loop (≈10 Hz, no LLM).** Owns the body: homeostasis, world interaction, prediction error, and episodic memory.
- **Slow loop (LLM, event-triggered).** Owns deliberation: receives a versioned snapshot of "the moment," returns an intention, which is translated into an action queue.

The creature keeps living between slow-loop calls. The cortex is consulted, not in charge of the pulse.

## Fast loop

```
tick():
    homestat.step(dt)          # update drives
    world.step(action)         # apply the current action
    prediction_error = predict() - observe()
    episodic.write(salient_events)
```

Responsibilities:

- Maintain homeostatic variables (energy, integrity, attention, social).
- Execute the current action queue.
- Compute prediction error against a lightweight forward model.
- Write salient events to episodic memory.
- Serve reflexes and instincts (see [procedural-layer.md](procedural-layer.md)).

The fast loop must never block on the slow loop. It runs on the world's time, not the model's.

## Slow loop

```
when trigger(drives, surprise, conflict):
    moment = build_moment(snapshot)
    intention = cortex(moment)
    queue = translate(intention, action_contract)
    fast_loop.enqueue(queue, world_version=moment.version)
```

Responsibilities:

- Assemble a versioned snapshot of drives, salient events, active goals, and retrieved memories.
- Consult the cortex with that snapshot.
- Translate the returned intention into typed actions.
- Tag every action with the world version it was formed against.

## The three-tier extension

The original sketch has two clocks. The procedural layer adds a third, faster tier:

| Tier | Rate | Learned? | Role |
|---|---|---|---|
| Reflex arc | sub-tick | No | Fixed stimulus→action; survival-critical |
| Fast loop (instinct) | ≈10 Hz | Hand-coded | Expressive primitives; character |
| Slow loop (cortex) | event-driven | n/a | Goals, novelty, teaching, reflection |
| Procedural routines | compiled | Yes | Learned action sequences; run without the cortex |

Reflexes preempt the queue. Instincts produce behavior. The cortex selects goals and teaches routines. Procedural routines expand goals into actions inside the fast loop. See [procedural-layer.md](procedural-layer.md) for the full design.

## Data flow

```
world
  │
  ▼
fast loop ──▶ homeostat ──▶ drives
  │  ▲
  │  └──▶ episodic memory
  │
  ▼
action queue ◀── translate ◀── slow loop ◀── trigger
                                   │
                                   ▼
                                cortex
```

The fast loop is the only writer of world actions. The slow loop never touches the world directly; it only proposes, and the fast loop validates and executes.

## Staleness and versioning

The slow loop is slow. At 10 Hz ticks and multi-second model latency, an intention can arrive 20–50 ticks late. The world has moved.

- Every snapshot carries a `world_version` and `built_at`.
- Every intention is tagged with the version it was formed against.
- The fast loop drops or downgrades intentions whose version is stale by more than a configurable threshold.
- The queue is a first-class object: entries carry a TTL, invalidation conditions, and the version they depend on.

## Why not one loop

A single loop with the model in it couples the creature's reaction time to model latency. It also makes the model the creature, which is the thing the project is defined against.

## Why not full subsumption

Brooks-style subsumption is a proven architecture, but it was designed for robots with fixed behaviors and no deliberation. Vivarium keeps the layering but adds a deliberative organ and a contract between layers. The difference is the action contract and the versioned snapshot. Subsumption did not need them because it did not have a slow, expensive, unreliable deliberator.

## References

Brooks (1986, 1991); Orkin (2006); Colledanchise and Ögren (2018); Buttazzo (2011); Sumers et al. (2023). Full entries in [references.md](references.md).

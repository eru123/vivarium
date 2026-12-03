# The Architecture

- **Status:** Design sketch. Not implemented.
- **Role:** Canonical design and spec record (AGENTS.md, section 8).
- **Last updated:** 2026-12-04

## The layering

```
world
  ├── vivarium (app, container, body)
  │     └── soma (life, processor, soul)
  │           ├── cortex (organ)
  │           ├── cortex (organ)
  │           ├── ...
  │           └── homeostat (self-regulating core)
  └── ...
```

The world is the platform. The vivarium is the app that uses the soma. The soma contains the cortexes and the homeostat. The homeostat regulates the soma and repairs it.

## Process model and deployment

The soma is the main process for all cortexes. The cortexes can be child processes or threads of the soma. The parent of the soma is the vivarium, or the soma can run independently.

```
vivarium (optional parent)
  └── soma (main process)
        ├── cortex (child process or thread)
        ├── cortex (child process or thread)
        └── homeostat (inside the soma)
```

There are two deployment modes:

- **Embedded.** The vivarium is the parent of the soma. The SDK uses local IPC: pipes, Unix sockets, shared memory, or a local HTTP endpoint.
- **Standalone.** The soma runs independently, as a service or in a container. The vivarium connects to it. The SDK uses a network API: HTTP, gRPC, or WebSocket.

The soma owns its data home. The data home is the unit of portability: run the soma in an isolated world, export the data home, import it into the live world, and the soma adapts.

A soma exists only while it has at least one vivarium. When the last vivarium disconnects, the soma saves its state and terminates. A single soma can serve multiple vivariums; the shared state keeps a per-vivarium namespace.

## The soma as the integration layer

The soma is the shared workspace. The cortexes are the specialists. The homeostat is the control shell.

The shared state holds:

- The task.
- The pose, or the soma's current state.
- The map, or the soma's model of the world.
- The plan.
- The sensor readings.

The cortexes read and write to the shared state. The homeostat coordinates and detects failures.

## The cortexes

The cortexes are the organs. They can be heterogeneous:

- A log reader.
- A process watcher.
- A file writer.
- A network probe.
- A planner.
- A chat cortex (the LLM).
- A balance sensor.
- A wheel controller.

Each cortex is dedicated to a purpose. They share information through the soma.

## The homeostat

The homeostat is the self-regulating core. It does at least five things:

1. It maintains stability. It detects disturbances and corrects them.
2. It gives each cortex its job. It allocates the organs.
3. It provides muscle memory. It compiles repeated behavior into fast routines.
4. It provides fast instinctive judgment. It acts without deliberation.
5. It runs the behind-the-back thinking that manages all the cortexes.

The homeostat is the fast loop. It ticks at ≈10 Hz, maintains the drives, computes prediction error, writes episodic memory, and serves reflexes and instincts.

## The action contract

The action contract is the typed, validatable interface between the cortexes and the soma and world. A cortex emits intentions; the soma validates them against the shared state and the world; the homeostat can veto them.

The contract is modality-agnostic. It does not privilege the chat cortex. A log reader, a file writer, and a chat cortex all use the same contract.

## The slow loop

The slow loop is a cortex's deliberation loop. It is not the whole soma. The chat cortex, when present, runs on the slow loop:

```
when trigger(drives, surprise, conflict):
    moment = build_moment(snapshot)
    intention = cortex(moment)
    queue = translate(intention, action_contract)
    soma.enqueue(queue, world_version=moment.version)
```

The moment is a compressed snapshot of the shared state. The cortex returns an intention. The soma translates it into typed actions.

## The repair loop

When a cortex is incompatible with the world, the soma repairs it:

1. Detect.
2. Diagnose.
3. Isolate.
4. Replace.
5. Test.
6. Learn.

See [repair-loop.md](repair-loop.md).

## The discovery model

The soma does not get a spec of the world. It probes, observes errors, and builds a model of its affordances. See [theory.md](theory.md) and [repair-loop.md](repair-loop.md).

## The task model

The soma operates in six phases: wake up, stand up, localize, orient, plan, execute. See [task-model.md](task-model.md).

## The exploration policy

The soma explores by need when something fails, and by curiosity when nothing is wrong. Both modes are bounded by a hard safety constraint. See [exploration-policy.md](exploration-policy.md).

## Staleness and versioning

The slow loop is slow. At 10 Hz ticks and multi-second latency, an intention can arrive 20 to 50 ticks late. The world has moved.

- Every snapshot carries a `world_version` and `built_at`.
- Every intention is tagged with the version it was formed against.
- The soma drops or downgrades intentions whose version is stale by more than a configurable threshold.
- The queue is a first-class object: entries carry a TTL, invalidation conditions, and the version they depend on.

## Why not one loop

A single loop with a cortex in it couples the soma's reaction time to that cortex's latency. It also makes the cortex the creature, which is the thing the project is defined against.

## References

Brooks (1986, 1991); Ashby (1952); Cannon (1932); Friston (2010); Baars (1988); Kephart and Chess (2003); Lungarella, Metta, Pfeifer, and Sandini (2003); Thrun, Burgard, and Fox (2005); LaValle (2006); Rawlings, Mayne, and Diehl (2017). Full entries in [references.md](references.md).

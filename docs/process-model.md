# The Process Model

- **Status:** Active theory. The soma as the main process, the cortexes as its children.
- **Last updated:** 2026-12-04

## The process tree

```
vivarium (optional parent)
  └── soma (main process)
        ├── cortex (child process or thread)
        ├── cortex (child process or thread)
        ├── ...
        └── homeostat (inside the soma)
```

The soma is the main process for all cortexes. It can spawn processes for cortexes, but the parent of a cortex process is the soma. The parent of the soma is the vivarium, or the soma can run independently, depending on the setup.

## The two deployment modes

**Embedded.** The vivarium is the parent of the soma. The soma runs as a child process of the app. The SDK uses local IPC: pipes, Unix sockets, shared memory, or a local HTTP endpoint.

**Standalone.** The soma runs independently, as a service or in a container. The vivarium connects to it. The SDK uses a network API: HTTP, gRPC, or WebSocket. The soma still needs at least one vivarium; without one, it terminates.

## The vivarium dependency

A soma exists only while it has at least one vivarium. A soma without a vivarium has no purpose, so it is killed the moment the last vivarium disconnects.

A single soma can serve multiple vivariums. This is unusual, but it is allowed. The soma is the ops team; the vivariums are the apps it serves. The soma's shared state must keep a per-vivarium namespace so the cortexes do not mix data between apps.

The lifecycle:

- **Vivarium connects.** The soma spawns (or a soma is assigned), loads its data home, and starts serving.
- **Vivarium disconnects.** If other vivariums remain, the soma keeps serving. If it was the last vivarium, the soma saves its state to the data home and terminates.
- **No vivarium.** The soma does not run. There is no idle soma.

The data home is the persistent artifact. The soma process is ephemeral. The data home survives the soma's death; a new soma is spawned when a vivarium connects again.

## The lifecycle

- The soma owns its cortexes. It creates them, monitors them, archives them, and replaces them.
- If a cortex crashes, the soma detects the failure and restarts or replaces it.
- If the soma dies, its cortexes die with it. The data home survives, so the soma can be restarted and restored.
- The homeostat is inside the soma. It manages the cortex lifecycle and the repair loop.

## The data home

The soma's data and created cortexes live in a single place: the data home. The data home is owned by the soma. It is the unit of portability.

The dry run:

1. Run the soma in an isolated world.
2. Let it go through the six phases and build its data home.
3. Export the data home.
4. Import it into the live world.
5. The soma boots, detects the new environment, adapts, and runs.

The data home is plug and play because it carries the soma's memory, skills, and cortexes.

## The SDK

The SDK is the interface between the soma and the vivarium.

- The vivarium implements the SDK.
- The soma talks through the SDK.
- The vivarium does what the soma instructs.
- The soma does not need to know the app's internals; it needs to know the SDK.

The SDK is the action contract in product form. It must support both deployment modes: local IPC for embedded, network API for standalone.

## The configuration

The soma boots with a configuration that states its purpose. The configuration tells the soma what it is for: an ops team for a booking system, a billing auditor, a mail sender, and so on.

The configuration is not a spec of the world. It is a statement of intent. The soma still discovers the world through probing.

## The implications

- The soma is the unit of deployment, recovery, and portability.
- The cortexes are the unit of work.
- The data home is the unit of memory.
- The SDK is the unit of integration.
- The homeostat is the unit of regulation.

## References

See [theory.md](theory.md), [ontology.md](ontology.md), [architecture.md](architecture.md), and [references.md](references.md).

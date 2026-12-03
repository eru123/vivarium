# The Ontology

- **Status:** Active. The five-part model and its relationships.
- **Last updated:** 2026-12-04

## Vivarium

The vivarium is the app, the container, the body. It has a purpose and a physical form. It uses the soma. It is dead without the soma.

The vivarium can be anything: an app, a composer, an orchestrator, a server, a robot. In this project, the vivarium is the desktop or server app we build.

The vivarium does not provide the organs. The soma brings its own organs. The vivarium provides the interface: the sensors and actuators, the files and processes, the network and the budget.

Examples:

- A fictional gun that cannot do anything without a reactor. The gun is the vivarium; the reactor is the soma.
- Wall-E. The robot body is the vivarium; the chip is the soma.
- A desktop or server app. The app is the vivarium; the process is the soma.

## Soma

The soma is the life, the processor, the soul. It is the unity of the cortexes. It contains the cortexes, the homeostat, memory, personality, experiences, and skills.

The soma is independent, portable, and replaceable. It can be taken out of one vivarium and put into another. It can come pre-made with personality, memory, experiences, and skills. You can buy a martial-arts skill and install it in the soma.

The soma is the persistent, valuable entity. The vivarium is interchangeable. Death of the vivarium is not death of the soma; the soma can be moved. Death of the soma is the real death.

## Cortex

The cortexes are the organs inside the soma. Each is dedicated to a purpose. They can be heterogeneous: two brains, two hearts, no hands or feet, wings, wheels. They can be software: a log reader, a file writer, a process watcher, a scheduler.

The cortexes are individual, but they share one soma. They share the same information and work together as one organism. The soma is the integration layer.

A chat cortex is one cortex among many. Its absence is not a deficit in the soma. It is a different configuration of the body. A soma without a chat cortex is still a whole organism, with other organs for sensing and expressing.

## World

The world is the platform, the environment. It defines what is possible. It shapes the cortex, the soma, and the vivarium.

Different worlds produce different forms: land, sea, air, extreme places, space; Linux, Windows, a server, a desktop. The world is why species differ. It is why the soma must adapt.

The world is not declared by the vivarium. The soma discovers it.

## Homeostat

The homeostat is the self-regulating core of the soma. It is the biological comparator that adapts to disturbances to maintain stability. It does at least five things:

1. It maintains stability. It detects disturbances and corrects them.
2. It gives each cortex its job. It allocates the organs.
3. It provides muscle memory. It compiles repeated behavior into fast routines.
4. It provides fast instinctive judgment. It acts without deliberation.
5. It runs the behind-the-back thinking that manages all the cortexes.

The homeostat is the operating system of the soma. It is the background process that keeps the body alive and coordinates the organs. It is the wisdom granted after life.

## The relationships

- The vivarium uses the soma.
- The soma contains the cortexes and the homeostat.
- The soma and the vivarium live in the world.
- The world shapes all of it.
- The homeostat regulates the soma and repairs it.

## The compatibility boundary

A cortex is built for a world. If the world does not match the cortex's assumptions, the cortex produces errors. A cortex built for Windows on a Linux world is incompatible.

The compatibility boundary is the interface between the cortex and the world. It is not declared by the vivarium. It is discovered by the soma through probing.

## The organ lifecycle

- **Create.** The soma grows or installs a new cortex.
- **Activate.** The cortex starts working.
- **Archive.** The soma deactivates the cortex and stores it.
- **Restore.** The soma reactivates an archived cortex.
- **Replace.** The soma archives the old cortex and activates a new one.

The archive preserves the old organs and their skills. The soma can return to a compatible vivarium later.

## The shared soma

The cortexes are many, but the information is one. The soma is the shared workspace that lets them work as one organism. The shared state holds the task, the pose, the map, the plan, and the sensor readings. The homeostat coordinates.

## The process model

The soma is the main process for all cortexes. It can spawn processes for cortexes, but the parent of a cortex process is the soma. The parent of the soma is the vivarium, or the soma can run independently, depending on the setup.

```
vivarium (optional parent)
  └── soma (main process)
        ├── cortex (child process or thread)
        ├── cortex (child process or thread)
        └── homeostat (inside the soma)
```

The soma owns its cortexes and its data home. If a cortex crashes, the soma restarts or replaces it. If the soma dies, its cortexes die with it, but the data home survives.

## The vivarium dependency

A soma exists only while it has at least one vivarium, or while it has work in progress. A soma without a vivarium and without work has no purpose, so it is killed. A vivarium must call the soma to wake it up. If the last vivarium disconnects while the soma has work, the soma finishes the work, saves, and exits. A force stop exits immediately.

A single soma can serve multiple vivariums. The soma's shared state must keep a per-vivarium namespace so the cortexes do not mix data between apps.

The data home is the persistent artifact. The soma process is ephemeral. The data home survives the soma's death; a new soma is spawned when a vivarium calls it again.

## The data home

The data home is `~/.soma-d` on Windows, macOS, and Linux. It is a local git repository. The soma commits at checkpoints and can revert to a previous commit. Tracked: config, cortexes, memory, skills, repair history. Ignored: secrets, logs, caches, models, embeddings, socket files, PID files, lock files, environment-specific paths.

The data home is the unit of portability. Copy it or clone it to move the soma to another machine.

## The vivarium SDK

The vivarium SDK is called `vivarium`. It is written in JavaScript or TypeScript. The vivarium is the app that implements the SDK. The soma is the server; the vivariums are clients. The transport is a local socket: a Unix domain socket on macOS and Linux, a named pipe on Windows. No TCP port. No network exposure.

## The examples

- **The gun.** The gun is the vivarium; the reactor is the soma. The gun cannot do anything without the reactor. The reactor is the power and the life.
- **Wall-E.** Wall-E is the vivarium; the chip is the soma. The chip is an independent soma. You can take it out and put in a new one.
- **The martial-arts skill.** The soma can come pre-made with personality, memory, experiences, and skills. You can buy a skill and install it in the soma.
- **The two-wheel robot.** The wheels are cortexes; the balance sensor is another cortex. The soma integrates them into one control loop.
- **The desktop or server app.** The app is the vivarium; the process is the soma. The log reader, the process watcher, the file writer, and the network probe are cortexes. The health checks and resource monitors are the balance sensors.

## References

See [theory.md](theory.md), [repair-loop.md](repair-loop.md), [task-model.md](task-model.md), and [references.md](references.md).

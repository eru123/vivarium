# The Process Model

- **Status:** Active theory. The soma as a singleton local service.
- **Last updated:** 2026-12-04

## The process tree

```
vivarium A ─┐
vivarium B ─┼── soma (singleton local service)
vivarium C ─┘     ├── cortex (child process or thread)
                  ├── cortex (child process or thread)
                  ├── ...
                  └── homeostat (inside the soma)
```

The soma is a singular independent process. Any app can implement the vivarium SDK to talk to it. The soma is the server; the vivariums are clients. The one-to-many relationship is the default: one soma, many vivariums.

The soma is the main process for all cortexes. It can spawn processes for cortexes, but the parent of a cortex process is the soma.

## The deployment

The soma runs as a standalone local service. The vivariums connect through the SDK. The soma listens on a local socket: a Unix domain socket on macOS and Linux, a named pipe on Windows. No TCP port. No network exposure.

The soma is purpose-bound: it exists only while it has at least one vivarium, or while it has work in progress. A vivarium must call the soma to wake it up. When the last vivarium disconnects, the soma checks its work: if it has none, it saves its state and terminates; if it has work, it continues until the work is done, then saves and terminates. A force stop exits immediately.

## The lifecycle states

```
dormant → (vivarium call) → waking → running
running → (last vivarium disconnects, no work) → saving → dormant
running → (last vivarium disconnects, work in progress) → busy
busy → (work done) → saving → dormant
running or busy → (force stop) → dormant
```

The busy exemption protects the soma from a vivarium crash: if a vivarium dies mid-task, the soma finishes the task and then exits.

## The data home

The data home is `~/.soma-d` on Windows, macOS, and Linux. It contains:

- `config/`: the configuration.
- `cortexes/`: the cortex code.
- `data/`: the structured data, including the SQLite database.
- `logs/`: the trace.
- `state/`: the runtime state.
- `.git/`: the local git repository.

The data home is a local git repo. The soma commits at checkpoints and can revert to a previous commit. Some data is tracked; some data is gitignored.

- **Tracked:** config, cortexes, memory, skills, repair history.
- **Ignored:** secrets, logs, caches, models, embeddings, socket files, PID files, lock files, environment-specific paths.

The data home is the unit of portability. Copy it or clone it to move the soma to another machine.

## The lifecycle

- The soma owns its cortexes. It creates them, monitors them, archives them, and replaces them.
- If a cortex crashes, the soma detects the failure and restarts or replaces it.
- If the soma dies, its cortexes die with it. The data home survives, so the soma can be restarted and restored.
- The homeostat is inside the soma. It manages the cortex lifecycle and the repair loop.

## The SDK

The SDK is called `vivarium`. It is written in JavaScript or TypeScript, so it can be integrated into most projects. The vivarium is the app that implements the SDK.

- The vivarium implements the SDK.
- The soma talks through the SDK.
- The vivarium does what the soma instructs.
- The soma does not need to know the app's internals; it needs to know the SDK.

The SDK is the action contract in product form. It abstracts the local socket transport.

## The languages

- **Vivarium SDK:** JavaScript or TypeScript, published as `vivarium`.
- **Soma and cortexes:** Python. The soma can generate and load Python cortexes, so it engineers itself.

## The git-backed state

The data home is a local git repo. The soma commits at checkpoints:

- After a successful task.
- After a repair.
- Before a risky change.

The soma can revert to a previous commit if something goes wrong. The git history is the soma's memory of its own state changes.

## The dry run and plug and play

1. Run the soma in an isolated world with a test vivarium.
2. Let it go through the six phases and build its data home.
3. Commit the data home.
4. Clone or copy the data home into the live world.
5. The soma boots, detects the new environment, adapts, and runs.

## The implications

- The soma is the unit of deployment, recovery, and portability.
- The cortexes are the unit of work.
- The data home is the unit of memory.
- The SDK is the unit of integration.
- The homeostat is the unit of regulation.

## References

See [theory.md](theory.md), [ontology.md](ontology.md), [architecture.md](architecture.md), and [references.md](references.md).

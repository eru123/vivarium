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

## Technical design

**Singleton soma.** One soma per user or machine. The soma is an independent local service. Any app can implement the vivarium SDK to talk to it. The soma is the server; the vivariums are clients. The one-to-many relationship is the default.

**Data home.** `~/.soma-d` on Windows, macOS, and Linux. It contains config, cortexes, data, logs, state, and the git repository. It is a local git repo: the soma commits at checkpoints and can revert to a previous commit. Tracked: config, cortexes, memory, skills, repair history. Ignored: secrets, logs, caches, models, embeddings, socket files, PID files, lock files, environment-specific paths.

**Languages.** The vivarium SDK is JavaScript or TypeScript, published as `vivarium`. The soma and cortexes are Python. The soma can generate and load Python cortexes.

**Transport.** Local socket programming: Unix domain sockets on macOS and Linux, named pipes on Windows. No TCP port. No network exposure. The SDK abstracts the transport.

**Protocol.** Newline-delimited JSON (NDJSON) over the local socket. A request is `{ "id", "type": "request", "method", "payload" }`. A response is `{ "id", "type": "response", "ok", "result" }` or `{ "id", "type": "response", "ok": false, "error" }`. An event is `{ "type": "event", "event", "payload" }`. The first methods are `wake`, `discover`, `ping`, `status`, `echo`, `task`, and `stop`. The SDK connects to the socket; if the socket is not available, it spawns the soma with `serve` and waits.

**Deployment.** The soma runs as a standalone local service. The vivariums connect through the SDK. The soma is purpose-bound: it runs only while at least one vivarium is connected, or while it has work in progress. A vivarium must call the soma to wake it up. When the last vivarium disconnects, the soma saves and exits unless it has work.

**Installer.** The repository is the single distributor. It contains the installer scripts, the soma, the SDK, and the cortexes. The installer is a one-line command per platform: a shell script for macOS and Linux, a PowerShell script for Windows. It downloads the release zip and extracts it into `~/.soma-d`. It downloads a self-contained Python into `~/.soma-d/python`. It creates a virtual environment in `~/.soma-d/venv`, installs the soma, initializes the data home as a git repo, and sets up the PATH. The bins, the Python, the venv, the logs, and the secrets are gitignored.

**Model providers.** The first supported providers are custom base URLs (Anthropic-compatible), OpenAI chat completions, and OpenAI responses. Individual providers are not supported yet. The configuration lives in `~/.soma-d/config/`. The API keys are secrets and are gitignored.

## Repository layout

```
/
├── install.sh
├── install.ps1
├── soma/           # Python package
├── vivarium/       # JS package (vivarium SDK)
├── cortexes/       # Python cortex modules
├── docs/
├── AGENTS.md
├── CLAUDE.md
└── README.md
```

The repo is the single distributor. The installer downloads the release zip, extracts it into `~/.soma-d`, and sets up the runtime. The data home's `.gitignore` excludes the bins, the Python, the venv, the logs, the caches, the secrets, and the runtime files.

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

The cortexes are the organs. Each is a Python module with a `Cortex` subclass and a `handle` method. Methods are invoked as `<name>.<method>`.

The first cortexes:

- `system`: system info, health, disk, memory, processes.
- `filesystem`: list, read, write, exists, mkdir, remove. Restricted to allowed roots.
- `scheduler`: add, list, remove, run. Runs cortex methods on an interval.
- `http`: get, post, request.
- `database`: query, execute, tables. SQLite.
- `mail`: send.
- `calendar`: events, reminders, add, remove.
- `notifier`: notify, list.
- `auditor`: check, report.
- `logger`: tail, search, rotate.
- `backup`: create, list, restore.
- `cleanup`: run, preview.
- `billing`: subscriptions, add_subscription, record_payment, balance, upcoming.
- `invoicing`: create, list, mark_paid, render.
- `notes`: add, list, search.
- `documents`: create_markdown, read.
- `process`: list, start, stop, status.
- `search`: files, text.

Destructive methods require `confirm: true`. The filesystem and search cortexes restrict paths to allowed roots. The scheduler keeps the soma alive while it has jobs.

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

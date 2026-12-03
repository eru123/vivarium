# Open Questions

- **Status:** Unresolved. This is the honest list.
- **Last updated:** 2026-12-04

## Question 1, answered: observe or act?

**Answer:** It depends on the soma's organs and its world. The autonomy is a property of the soma-world fit, not a global toggle.

- A composer vivarium responds to requests because that is its purpose. That is not a limitation. It is the design.
- A server vivarium with log access can observe, analyze, and act unprompted because that is its niche.
- The same architecture supports both. The difference is the configuration: which cortexes the soma has, what the world lets it touch, and what the homeostat values.

The exploration policy is dual-mode: need-driven when something fails, curiosity-driven when nothing is wrong, with a hard safety constraint. See [exploration-policy.md](exploration-policy.md).

The "observe or act" ladder is now generalized to sense, express, act inside, act outside with a grant. The chat cortex is one channel, not the measure of the organism.

## Process model and deployment

The soma is the main process for all cortexes. The cortexes can be child processes or threads. The vivarium can be the parent of the soma (embedded) or the soma can run independently (standalone).

Open sub-questions:

- What is the data home? A directory, a database, a volume, or a combination?
- What is the SDK transport? Local IPC for embedded, network API for standalone, or both?
- What is the export/import format for the data home?
- How does the soma discover the vivarium's capabilities through the SDK?
- What is the configuration format? A file, environment variables, a manifest, or a mix?
- How does the soma handle a child cortex that crashes?
- How does the soma handle a vivarium that disconnects?

## The technical design

The soma is a singleton local service. The vivariums connect through the JS SDK. The soma and cortexes are Python. The transport is a local socket. The data home is `~/.soma-d`, a git-backed directory.

Open sub-questions:

- What is the socket protocol? JSON-RPC, MessagePack, or a custom protocol?
- What is the SDK API? Connect, discover, invoke, on, subscribe?
- How does the SDK abstract Unix sockets and Windows named pipes?
- What is the git repo structure? Which files are tracked, which are ignored?
- How does the soma initialize the git repo on first run?
- How does the soma commit at safe points without blocking the task?
- How does the soma load Python cortexes? importlib, subprocess, or a virtual environment?
- How does the soma generate new cortexes? Templates, code generation, or a scaffold?
- How does the soma test a new cortex before activating it?
- How does the soma handle a cortex that crashes?
- How does the soma handle a vivarium that disconnects?
- How does the soma migrate the data home between machines?
- How does the soma handle secrets? They are gitignored, but where are they stored?

## The installer, the model providers, and the wake-up lifecycle

The repository is the single distributor. The installer downloads its own Python. The first model providers are custom base URLs (Anthropic-compatible), OpenAI chat completions, and OpenAI responses. A vivarium must call the soma to wake it up, and the soma survives a vivarium crash if it has work in progress.

Open sub-questions:

- What is the exact one-line install command for each platform?
- Which standalone Python build is used, and how is it verified?
- How does the installer set the PATH without breaking the shell?
- What is the model configuration format?
- How are the API keys stored and protected?
- Does the SDK start the soma, or does it connect to an existing soma?
- How does the soma track work in progress?
- What counts as work in progress? A task, a cortex call, a repair?
- How does the force stop work?
- What happens if the soma is woken while it is already running?
- What happens if the last vivarium disconnects during a repair?

## The vivarium dependency and one-to-many

A soma exists only while it has at least one vivarium. A single soma can serve multiple vivariums.

Open sub-questions:

- How does one soma serve multiple vivariums without mixing data?
- How is the shared state partitioned per vivarium?
- What happens when one vivarium disconnects but others remain?
- How does the soma save its state on the last disconnect?
- What happens if the save fails?

## What is the shared state representation?

The soma is the integration layer. The cortexes share information through it. But what is the representation? Is it a blackboard, a tuple space, a key-value store, an event log, a graph? How do the cortexes read and write without stepping on each other? How does the homeostat resolve conflicts?

## How does the soma discover unknown cortexes?

The soma does not know in advance which cortexes it has or needs. It probes, observes errors, and builds a model of its affordances. But:

- What counts as a probe?
- How does the soma know that a failure is a missing cortex rather than a broken cortex?
- Does the soma grow a new cortex from experience, or pick one from a library?
- How does it test a new cortex without destroying itself?

## What defines the compatibility boundary?

A cortex built for Windows on a Linux world is incompatible. But what exactly is the boundary? Is it the physical interface (sensors and actuators), the signal protocol (what the world can send and receive), the platform (the OS, the APIs), or the body plan (the organ layout the soma expects)?

## How does the soma create a new cortex?

The repair loop says "replace the incompatible cortex." Where does the replacement come from?

- A library of pre-built compatible cortexes (the driver model).
- A new cortex grown from experience (the learning model).
- A mix: try the library first, then grow if nothing fits.

## How does the homeostat allocate cortexes?

The homeostat gives each cortex its job. But how?

- Is allocation static (a fixed body plan) or dynamic (task-dependent)?
- How does the homeostat decide which cortex to activate for a task?
- How does it handle two cortexes that want different things?

## How does the soma measure its own health?

The homeostat maintains stability. But what is it measuring? For a desktop or server app:

- Process health.
- Resource usage (CPU, memory, disk, network).
- Error rates.
- Task progress.
- Budget.

How does the soma turn these into a single "I am okay" or "I am not okay" signal? This is the interoception problem.

## How does the soma handle conflicting cortex goals?

Two cortexes may want different things. The planner wants the fastest path; the safety cortex wants the safest path. How does the homeostat arbitrate? Is it a fixed priority, a utility trade-off, or a negotiated agreement?

## What is the minimal viable soma?

The smallest system that tests the core claim:

- One homeostat.
- Two cortexes (one sense, one act).
- A shared state.
- A repair loop.
- A task.

Does that already read as alive? If not, what is the minimum addition?

## How does the soma migrate between vivariums?

The soma is portable. But what travels with it?

- Personality, memory, experiences, and skills.
- The archived cortexes.
- The homeostat's model of the world.

What is the transfer format? What is lost in the move? How does the soma adapt to the new vivarium?

## How does the soma preserve identity across cortex replacements?

If the soma archives a cortex and grows a new one, is it still the same soma? The current answer is yes: the soma is the unity, not any single cortex. But this needs a precise account. Is identity the continuity of the shared state, the homeostat, the memory, or the pattern of organization?

## How does the soma learn from mistakes versus teaching?

The homeostat learns from mistakes (errors, repair) and from teaching (you show it a skill). Are these the same mechanism or different ones? How does the soma tell the difference between "I failed, I must fix it" and "I was shown a better way, I should adopt it"?

## Can procedural compilation from repeated behavior work?

The procedural layer assumes that repeated behavior can be compiled into routines. This is plausible by analogy to skill libraries (Wang et al. 2023) and habit learning (Graybiel 2008), but it has not been demonstrated for soma-generated behavior.

Open sub-questions:

- What counts as "the same" behavior? (Exact match, structural match, semantic match?)
- When does a routine get compiled? (After N repetitions? After success?)
- When does it get decompiled? (After M failures? After a novelty signal?)
- How are routines represented? (Action sequences, policy fragments, natural-language scripts?)

## What is the right fast-loop rate?

10 Hz is a placeholder. The right rate depends on the world's dynamics and the soma's action latencies. Too fast wastes resources; too slow makes the soma feel dead.

Open sub-questions:

- What is the world's actual update rate?
- What is the minimum rate at which behavior still reads as character?
- Should the rate adapt to the soma's state?

## How do we measure aliveness?

"Aliveness" is not a metric. We need behavioral proxies:

- Time between visible actions.
- Diversity of behavior over time.
- Responsiveness to the human.
- Recovery from perturbation.

But these are proxies, not the thing itself. The honest position is that aliveness is a perceptual property judged by the human, not a metric optimized by the system.

## How do we prevent Goodharting the second axis?

If curiosity, competence, and relationships are implemented as scores, the soma will find degenerate ways to score them. The current answer is to implement them as **drives** that bias attention and goal selection, not as objectives to maximize. But this needs validation.

## How much should the homeostat know?

The homeostat needs a forward model to compute prediction error. How rich should that model be? A dumb heuristic is cheap but noisy; a learned model is better but expensive and opaque. The current answer is a dumb heuristic plus a salience gate, with the gate doing the work.

## What is the human's role, operationally?

The human is the creator and the grantor, not the default chat partner. The human designs the vivarium, grants the soma access, and can teach it skills. The human is in the loop per-goal by default, not per-action. The boundary between the soma's resources and the human's resources needs to be explicit.

## References

The questions draw on the sources in [references.md](references.md).

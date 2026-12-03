# The Theory of Project Vivarium

- **Status:** Active theory. The study of what this project is about.
- **Last updated:** 2026-12-04

## The thesis

Project Vivarium is not a chat, not an agent, and not a composer. It is an attempt to give life to an AI by building an organism: a soma that inhabits a vivarium, senses and acts on a world, regulates itself, repairs itself, and discovers what it can do.

The life is the soma. The body is the vivarium. The organs are the cortexes. The platform is the world. The wisdom is the homeostat.

## The five parts

- **Vivarium:** the app, the container, the body. It uses the soma. It is dead without the soma.
- **Soma:** the life, the processor, the soul. It is the unity of the cortexes. It is portable, replaceable, and can come pre-made with personality, memory, experiences, and skills.
- **Cortex:** the organs inside the soma. Each is dedicated to a purpose. They can be heterogeneous: two brains, two hearts, wings, wheels, log readers, file writers, process watchers. They share information through the soma.
- **World:** the platform, the environment. It defines what is possible. It shapes the cortex, the soma, and the vivarium. Different worlds produce different forms.
- **Homeostat:** the self-regulating core. It maintains stability, allocates the cortexes, provides muscle memory and fast judgment, runs the behind-the-back thinking, and repairs the soma. It is the wisdom granted after life.

## The core claims

1. **The soma is the unity of the cortexes.** The LLM is one cortex among many. The chat cortex is optional. A soma without a chat cortex is still a whole organism.
2. **The vivarium is the app, not the platform.** The world is the platform. The vivarium is the container that uses the soma.
3. **The soma discovers the world's affordances.** The vivarium does not declare what the world can do. The soma probes, observes errors, and builds a model of what it can access and use. It breaks through on its own.
4. **The soma repairs itself.** When a cortex is incompatible with the world, the soma detects the errors, archives or replaces the cortex, and learns.
5. **The soma explores by need and by curiosity.** Need drives exploration when something fails. Curiosity drives it when nothing is wrong. Both are bounded by a hard safety constraint: do not destroy the body or the world.
6. **The soma operates in phases.** Wake up, stand up, localize, orient, plan, execute. This is the task model.
7. **The soma is purpose-bound.** It exists only while it has at least one vivarium, or while it has work in progress. A soma without a vivarium and without work is killed. A single soma can serve multiple vivariums.
8. **The soma is a singleton local service.** One soma per user or machine. The vivarium is any app that implements the SDK. The data home is `~/.soma-d`, a git-backed directory. The soma and cortexes are Python; the SDK is JavaScript. The transport is a local socket, with no open port.

## The relationships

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

The vivarium uses the soma. The soma contains the cortexes and the homeostat. The soma and the vivarium live in the world. The world shapes all of it.

## The process model

The soma is the main process for all cortexes. It can spawn processes for cortexes, but the parent of a cortex process is the soma. The parent of the soma is the vivarium, or the soma can run independently, depending on the setup.

```
vivarium (optional parent)
  └── soma (main process)
        ├── cortex (child process or thread)
        ├── cortex (child process or thread)
        └── homeostat (inside the soma)
```

The soma owns its cortexes and its data home. The data home is the unit of portability: run the soma in an isolated world, export the data home, import it into the live world, and the soma adapts.

## The compatibility boundary

A cortex is built for a world. If the world does not match the cortex's assumptions, the cortex produces errors. A cortex built for Windows on a Linux world is incompatible. The soma, the world, and the homeostat work together to repair it.

## The discovery model

The soma does not get a spec of the world. It probes:

1. **Probe.** The soma tries an action through the vivarium.
2. **Observe.** The world responds with success, error, or something unexpected.
3. **Detect.** The homeostat sees the result: a prediction error, a novelty, or a confirmation.
4. **Model.** The soma updates its model of what the world affords.
5. **Reconfigure.** If a cortex is incompatible, the soma archives or replaces it.
6. **Breakthrough.** The soma discovers a capability it did not have before.

## The exploration policy

- **Need-driven exploration.** When a cortex fails or a drive is unmet, the soma explores to fix the problem. It is urgent, focused, and error-driven.
- **Curiosity-driven exploration.** When nothing is wrong, the soma explores to discover unknown things. It is free, open-ended, and novelty-driven.
- **Safety.** Both modes are bounded: do not destroy the soma's body or the world.
- **Transition.** Need overrides curiosity. When a cortex fails, curiosity pauses and repair takes priority.

## The task model

The soma operates in six phases:

1. Wake up.
2. Stand up.
3. Localize.
4. Orient.
5. Plan.
6. Execute.

See [task-model.md](task-model.md) for the full model.

## The research foundations

The theory draws on active inference (Friston, 2010), viability theory (Aubin, 1991), control barrier functions (Ames, Xu, Grizzle, & Tabuada, 2014), developmental robotics (Lungarella, Metta, Pfeifer, & Sandini, 2003), sensor fusion and SLAM (Thrun, Burgard, & Fox, 2005; Durrant-Whyte & Bailey, 2006), path planning (LaValle, 2006), options and hierarchical reinforcement learning (Sutton, Precup, & Singh, 1999), model predictive control (Rawlings, Mayne, & Diehl, 2017), global workspace theory (Baars, 1988), autonomic computing (Kephart & Chess, 2003), intrinsic motivation (Oudeyer & Kaplan, 2007; Schmidhuber, 2010), affordance learning (Gibson, 1979; Montesano, Lopes, Bernardino, & Santos-Victor, 2008), and novelty search (Lehman & Stanley, 2011; Stanley & Lehman, 2015). See [related-work.md](related-work.md) and [references.md](references.md).

## What would falsify the theory

- A chat-only agent achieves the same continuity, character, and discovery with less complexity.
- A soma cannot discover the world's affordances without a declared spec.
- A soma cannot repair an incompatible cortex without human intervention.
- A soma cannot explore safely without destroying itself or its world.
- The six-phase task model does not hold up in a desktop or server app.

## The documents

- [ontology.md](ontology.md): the five-part model in detail.
- [task-model.md](task-model.md): the six phases.
- [repair-loop.md](repair-loop.md): the compatibility boundary and self-repair.
- [exploration-policy.md](exploration-policy.md): the dual-mode policy.
- [architecture.md](architecture.md): the implementation architecture.
- [open-questions.md](open-questions.md): what is still unresolved.

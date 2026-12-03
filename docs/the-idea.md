# The Idea: The Soma as the Living Unity

- **Status:** Core claim. See [evidence.md](evidence.md) for the epistemic status of each part.
- **Last updated:** 2026-12-04

## The claim

The soma is the creature. The LLM is one organ inside it, not the whole.

Stated more precisely: the persistence, identity, and continuity of an artificial organism live in the soma, which is the unity of the cortexes. The language model is one cortex among many. It can be removed, replaced, or absent, and the soma still lives.

## Why "organ" and not "creature"

An organ is:

- **Subordinate to the organism.** It can be removed, replaced, or fail without necessarily killing the organism.
- **Intermittently active.** It does not have to run continuously to be part of the body.
- **Stateless with respect to identity.** Its state is not the organism's state.
- **Replaceable.** A better organ can be swapped in; the organism persists.

A creature, by contrast, is the thing that persists. If the LLM is the creature, then every limitation of the model becomes a limitation of the creature: its latency becomes the creature's reaction time, its context window becomes the creature's memory, its hallucinations become the creature's delusions, and its cost becomes the creature's metabolic budget.

The organ framing deliberately accepts the model's limitations and routes around them. The soma's reaction time is the homeostat's tick. The soma's memory is its own memory. The model's errors are one organ's errors, not the organism's.

## The soma as the unity of the cortexes

The cortexes are individual, but they share one soma. They share the same information and work together as one organism. The soma is the integration layer.

This is the central wager of the project. The soma is not a chat loop with a cron job. It is a living system with many organs: a log reader, a process watcher, a file writer, a network probe, a planner, a chat cortex. The chat cortex is optional. A soma without a chat cortex is still a whole organism.

## Aliveness as a property of the soma

The design treats "aliveness", the quality of continuing to exist and behave between interactions, as a property of the soma, not the model. The soma is the process. The homeostat is the self-regulating core. The cortexes are the organs. The world is the platform.

The soma can be portable and replaceable. It can come pre-made with personality, memory, experiences, and skills. It can inhabit different vivariums. The vivarium is the app, the container, the body. The world is the platform that defines what is possible.

## Consequences

If the claim is taken seriously, several things follow:

1. **The soma is the creature.** The vivarium is the app. The world is the platform. The homeostat is the self-regulating core.
2. **The cortexes are many.** The LLM is one cortex. The chat cortex is optional. A soma without a chat cortex is still whole.
3. **The soma discovers the world.** The vivarium does not declare what the world can do. The soma probes, observes errors, and builds a model of its affordances.
4. **The soma repairs itself.** When a cortex is incompatible, the soma detects the errors, archives or replaces the cortex, and learns.
5. **The soma explores by need and curiosity.** Need drives exploration when something fails. Curiosity drives it when nothing is wrong. Both are bounded by a hard safety constraint.
6. **The soma operates in phases.** Wake up, stand up, localize, orient, plan, execute. This is the task model.

## Intellectual lineage

The idea is a synthesis of several established traditions:

- **Homeostasis:** Ashby's Homeostat (1952) demonstrated that a machine could maintain essential variables within bounds through reactive reorganization, without a central planner. Cannon (1932) named the wisdom of the body.
- **Subsumption:** Brooks (1986, 1991) showed that intelligence could be layered, with fast reactive layers that never wait for slower deliberative ones.
- **Predictive processing:** Rao and Ballard (1999) and Friston (2010) frame perception and action as prediction-error minimization.
- **Autopoiesis:** Maturana and Varela (1980) define living systems as self-producing; the soma is the organization, not any particular cortex.
- **Developmental robotics:** Lungarella, Metta, Pfeifer, and Sandini (2003) showed that robots can learn their body and environment through self-exploration.
- **Global workspace:** Baars (1988) described a shared workspace that integrates specialists into one conscious process. The soma is the workspace.
- **Autonomic computing:** Kephart and Chess (2003) named the self-configuring, self-healing, self-optimizing, self-protecting pattern. The homeostat is the biological version.

What is new here is the specific composition: a portable soma with many cortexes, a vivarium that uses it, a world that shapes it, a homeostat that regulates and repairs it, and a discovery-driven exploration policy.

## What would falsify the idea

The claim is falsifiable in engineering terms:

- If a chat-only agent achieves the same continuity, character, and discovery with less complexity, the soma framing is unnecessary.
- If a soma cannot discover the world's affordances without a declared spec, the discovery model fails.
- If a soma cannot repair an incompatible cortex without human intervention, the repair model fails.
- If a soma cannot explore safely without destroying itself or its world, the safety model fails.
- If the six-phase task model does not hold up in a desktop or server app, the operational theory fails.

## References

Ashby (1952); Brooks (1986, 1991); Cannon (1932); Rao and Ballard (1999); Friston (2010); Maturana and Varela (1980); Lungarella, Metta, Pfeifer, and Sandini (2003); Baars (1988); Kephart and Chess (2003). Full entries in [references.md](references.md).

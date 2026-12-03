# The Idea: The LLM as Organ

**Status:** Core claim. See [evidence.md](evidence.md) for the epistemic status of each part.

## The claim

The LLM must not be the creature. It must be an organ inside a creature that runs without it.

Stated more precisely: the persistence, identity, and continuity of an artificial creature should live in a process that runs continuously and can operate without the language model. The language model is consulted for deliberation — goal selection, novelty handling, planning, reflection — but it is not the seat of the creature's existence.

## Why "organ" and not "creature"

An organ is:

- **Subordinate to the organism.** It can be removed, replaced, or fail without necessarily killing the organism.
- **Intermittently active.** It does not have to run continuously to be part of the body.
- **Stateless with respect to identity.** Its state is not the organism's state.
- **Replaceable.** A better organ can be swapped in; the organism persists.

A creature, by contrast, is the thing that persists. If the LLM is the creature, then every limitation of the model becomes a limitation of the creature: its latency becomes the creature's reaction time, its context window becomes the creature's memory, its hallucinations become the creature's delusions, and its cost becomes the creature's metabolic budget.

The organ framing deliberately accepts the model's limitations and routes around them. The creature's reaction time is the fast loop's tick. The creature's memory is the process's memory. The model's errors are one organ's errors, not the organism's.

## Aliveness as a property of process

The design treats "aliveness" — the quality of continuing to exist and behave between interactions — as a property of the process, not the model. A process that ticks at 10 Hz, maintains homeostatic state, writes episodic memory, and responds to the world is doing the thing that makes a creature seem alive. The model adds deliberation on top of that; it does not supply the continuity.

This is the central wager of the project. It is an engineering hypothesis, not an established result. It could be wrong: it may turn out that the reactive process without the model is too thin to read as a character, or that the model's contributions are so load-bearing that the creature is only interesting when the model is speaking. The test is in [open-questions.md](open-questions.md).

## Consequences

If the claim is taken seriously, several things follow:

1. **Two clocks.** A fast loop without the LLM, and a slow loop with it. The clocks have different rates, different failure modes, and different costs.
2. **An explicit action contract.** The slow loop's output must be translated into something the fast loop can validate and execute. This interface is the most important joint in the system.
3. **Versioned context.** The slow loop receives a snapshot of the world; by the time it returns an intention, the world has moved. Intentions must be tagged to the snapshot they were formed against, and stale ones must be dropped.
4. **Event-driven deliberation.** The model should be consulted when something requires deliberation — a drive crossing a threshold, a surprise, a conflict — not on a fixed poll.
5. **Replaceability as an invariant.** If state leaks into the model's context in a way that cannot be reconstructed, the cortex is no longer an organ. The architecture should make it structurally impossible to depend on a particular model.
6. **Failure semantics by layer.** The enclosure can crash, the creature can die, and the organ can fail. These are different events with different responses.

## Intellectual lineage

The idea is not new in kind. It is a synthesis of several established traditions:

- **Homeostasis:** Ashby's Homeostat (1952) demonstrated that a machine could maintain essential variables within bounds through reactive reorganization, without a central planner.
- **Subsumption:** Brooks (1986, 1991) showed that intelligence could be layered, with fast reactive layers that never wait for slower deliberative ones, and that "intelligence without representation" was a coherent position.
- **Predictive processing:** Rao and Ballard (1999) and Friston (2010) frame perception and action as prediction-error minimization, which gives a principled role for surprise as a trigger for engagement.
- **Dual-process psychology:** Kahneman (2011) describes fast, automatic System 1 and slow, deliberate System 2; the two-clock model is an engineering echo of that distinction.
- **Autopoiesis:** Maturana and Varela (1980) define living systems as self-producing; the process-owned continuity claim is a weaker, engineering version of the idea that the organism is the organization, not any particular component.
- **Habit and goal-directed control:** Daw, Niv, and Dayan (2005) and Dolan and Dayan (2013) describe how habitual and goal-directed controllers compete, with uncertainty as a switch. The procedural layer in [procedural-layer.md](procedural-layer.md) is an engineering version of this.

What is new here is not any one ingredient but the specific composition: a homeostatic fast loop, an LLM as a deliberative organ, an explicit action contract, and procedural compilation between the two.

## What would falsify the idea

The claim is falsifiable in engineering terms:

- If a purely model-driven loop with a persistent external store achieves the same continuity, character, and cost profile with less complexity, the organ framing is unnecessary.
- If the fast loop alone cannot produce behavior that reads as character, the "aliveness without the model" wager fails.
- If the action contract cannot be made robust enough for real-world operation, the two-clock split is not viable.
- If procedural compilation does not reduce cortex calls per unit of behavior over time, the learning story is wrong.

## References

Ashby (1952); Brooks (1986, 1991); Kahneman (2011); Maturana and Varela (1980); Rao and Ballard (1999); Friston (2010); Daw, Niv, and Dayan (2005); Dolan and Dayan (2013). Full entries in [references.md](references.md).

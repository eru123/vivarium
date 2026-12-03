# Reflexes, Instincts, and Procedural Memory

**Status:** Design extension. v1 includes reflexes and instincts; procedural learning is v2.

## Three tiers

The word "instinct" covers three different things, and the distinctions matter for the build:

| Tier | Learned? | Speed | Role |
|---|---|---|---|
| Reflex | No | Fastest | Fixed stimulus→action; survival-critical; stateless |
| Instinct | No | Fast | Drive-linked expressive primitives; character |
| Procedural (muscle memory) | Yes | Fast | Compiled action sequences; run without the cortex |

### Reflex

Unlearned, fixed, fastest. The spinal cord. Fire-and-forget, survival-critical only. Examples: withdraw from resource exhaustion, drop a connection on error, release a lock.

### Instinct

Unlearned but drive-linked: hunger → seek, threat → withdraw, curiosity → attend. This is where the expressive primitives live: approach, avoid, attend, persist, abort, idle. Hand-coded in v1.

### Procedural

Learned, compiled from repetition, executed without deliberation. This is the tier the original diagram lacked, and it is the big addition.

## Compilation and decompilation

The procedural tier implies a flow the original design lacked: a time dimension.

- **Compilation:** the cortex repeatedly proposes the same goal→action sequence; the fast loop compiles it into a routine with a trigger condition. Now it runs without the LLM.
- **Decompilation:** a routine fails repeatedly under novelty → it is escalated back to the cortex. The skill "breaks down" and becomes deliberate again, like biological automaticity.

This bidirectional flow is how deliberate behavior becomes character, and how character adapts when the world changes.

## What changes

- **Arbitration:** reflexes must preempt the queue. A reflex that waits for the current plan to finish is not a reflex.
- **The action contract gets simpler:** the cortex emits goals; routines expand goals into actions inside the fast loop.
- **Memory gets a third type:** episodic, semantic, procedural.
- **Surprise gets better:** a routine failing is a high-value surprise signal.
- **The cortex's job changes:** from "decide what to do now" to "set goals, teach routines, and handle what the routines can't."

## What does not change

- The two clocks (now three: reflex arc < fast loop < slow loop).
- Drives as survival authority.
- Auditability of every shaping force.
- The LLM stays stateless and intermittent, in fact more so, because a competent creature needs it less.

## Build order

- **v1:** hand-coded reflexes and instincts. This gives the character-without-language property immediately.
- **v2:** procedural learning. The compilation mechanism is the most dangerous thing to build early. A bad routine compiler produces confident wrong behavior at high frequency.

## The organ lifecycle

The procedural tier is part of a larger organ lifecycle:

- **Create.** The soma grows or installs a new cortex.
- **Activate.** The cortex starts working.
- **Archive.** The soma deactivates the cortex and stores it.
- **Restore.** The soma reactivates an archived cortex.
- **Replace.** The soma archives the old cortex and activates a new one.

Muscle memory is part of the homeostat. Compilation turns repeated behavior into a fast routine. Decompilation turns a failing routine back into deliberate behavior. The organ lifecycle is how the soma adapts to a new body or a new world.

## The observable test

Cortex calls per unit of behavior should decline over time while competence rises. If the ratio stays flat as the creature develops, the procedural tier is not doing its job. The creature is still thinking its way through things it should have absorbed.

## References

Graybiel (2008); Dolan and Dayan (2013); Daw, Niv, and Dayan (2005); Squire (2004); Wang et al. (2023); Sutton and Barto (2018). Full entries in [references.md](references.md).

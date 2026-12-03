# Trigger Policy

**Status:** Design sketch. The original two-clock sketch contained a contradiction; this document resolves it.

## The contradiction

The original sketch described the slow loop as both:

- "every N ticks" (periodic polling), and
- "when drive > threshold or something surprising happens" (interrupt-driven).

These behave differently. Periodic polling wastes calls; pure interrupts starve deliberation when nothing surprising happens but the creature is drifting. The design must choose or combine them.

## The hybrid policy

**Heartbeat plus interrupts:**

- **Heartbeat:** a minimum deliberation interval. Even if nothing surprising happens, the cortex is consulted occasionally, to reflect, consolidate, and adjust goals.
- **Interrupts:** drive thresholds, surprise, conflict, and routine failure trigger immediate deliberation.
- **Refractory period:** after a call, a minimum interval before another call, to prevent oscillation.
- **Hysteresis:** thresholds have separate entry and exit points, to prevent bang-bang cycling.

## Drives as curves, not switches

Fixed binary thresholds oscillate. Drives should be utility curves: the probability of triggering deliberation rises smoothly as a drive approaches its bound. This gives graded urgency without a hard switch.

## Salience gate on surprise

Not all surprise is worth a cortex call. Sensor jitter, background processes, and filesystem noise are not. The salience gate asks:

1. **Is the surprise relevant to a drive?** (Does it change the creature's ability to satisfy a drive?)
2. **Is it novel?** (Has it happened recently? Is it already explained?)
3. **Is it actionable?** (Can the creature do something about it?)

Only surprise that passes all three triggers deliberation.

## Intrinsic motivation and the second axis

Homeostasis keeps the creature alive; it does not make it thrive. Intrinsic motivation research distinguishes knowledge-based and competence-based drives (Oudeyer and Kaplan 2007; Schmidhuber 2010). These should be implemented as **drives, not scores**, to avoid Goodharting: they bias attention and goal selection rather than being maximized.

## The cortical call budget

The creature has a budget: tokens, calls, wall-clock. The trigger policy is the budget's enforcement mechanism:

- Heartbeat calls are cheap and predictable.
- Interrupt calls are bounded by a rate limit and a refractory period.
- Routine failures get a separate, smaller budget, because they are high-value signals.

## What triggers a call

- A drive crossing its threshold (with hysteresis).
- A salient surprise.
- A conflict between the queue and a reflex or instinct.
- A routine failing repeatedly.
- The heartbeat interval elapsing.
- An explicit human request (if the human is in the loop).

## What does not

- Every tick.
- Every file change.
- Every background process.
- Every failed network call that is expected noise.

## The dual-mode exploration

The trigger policy also governs exploration. There are two modes:

- **Need-driven exploration.** When a cortex is failing or a drive is unmet, the soma explores to fix the problem. It is urgent, focused, and error-driven. It takes priority.
- **Curiosity-driven exploration.** When nothing is wrong, the soma explores to discover unknown things. It is free, open-ended, and novelty-driven. It is allowed only in a stable state.

**Transition rule:** need overrides curiosity. When a cortex fails, curiosity pauses and repair takes priority. When repair succeeds, curiosity resumes.

**Safety:** both modes are bounded. The soma must not destroy its body or its world. Curiosity probes with reversible, low-cost actions first.

See [exploration-policy.md](exploration-policy.md) for the full policy.

## References

Ashby (1952); Friston (2010); Itti and Baldi (2009); Oudeyer and Kaplan (2007); Schmidhuber (2010); Berlyne (1960). Full entries in [references.md](references.md).

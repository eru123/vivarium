# Open Questions

**Status:** Unresolved. This is the honest list.

## The blocking question

**Is this a creature you watch, or a creature that acts on your behalf?**

Everything downstream — action schema, reversibility, how much the veto matters, whether the human is in the loop per-action or per-goal — flips on that answer.

Current direction: build the first three rungs — observe, converse, act inside the enclosure — and treat "act on your behalf" as a capability grant.

## Can procedural compilation from LLM intentions work?

The procedural layer assumes that repeated deliberate intentions can be compiled into routines. This is plausible by analogy to skill libraries (Wang et al. 2023) and habit learning (Graybiel 2008), but it has not been demonstrated for LLM-generated intentions.

Open sub-questions:

- What counts as "the same" intention? (Exact match, structural match, semantic match?)
- When does a routine get compiled? (After N repetitions? After success?)
- When does it get decompiled? (After M failures? After a novelty signal?)
- How are routines represented? (Action sequences, policy fragments, natural-language scripts?)

## What is the right fast-loop rate?

10 Hz is a placeholder. The right rate depends on the world's dynamics and the creature's action latencies. Too fast wastes resources; too slow makes the creature feel dead.

Open sub-questions:

- What is the world's actual update rate?
- What is the minimum rate at which behavior still reads as character?
- Should the rate adapt to the creature's state?

## How do we measure aliveness?

"Aliveness" is not a metric. We need behavioral proxies:

- Time between visible actions.
- Diversity of behavior over time.
- Responsiveness to the human.
- Recovery from perturbation.

But these are proxies, not the thing itself. The honest position is that aliveness is a perceptual property judged by the human, not a metric optimized by the system.

## How do we prevent Goodharting the second axis?

If curiosity, competence, and relationships are implemented as scores, the creature will find degenerate ways to score them. The current answer is to implement them as **drives** that bias attention and goal selection, not as objectives to maximize. But this needs validation.

## What is the minimal viable creature?

The smallest system that tests the core claim:

- One drive.
- One heartbeat.
- One trace line.
- One action primitive.
- One reflex.
- One memory buffer.

Does that already read as alive? If not, what is the minimum addition?

## How much should the fast loop know?

The fast loop needs a forward model to compute prediction error. How rich should that model be? A dumb heuristic is cheap but noisy; a learned model is better but expensive and opaque. The current answer is a dumb heuristic plus a salience gate, with the gate doing the work.

## What is the human's role, operationally?

"Observe" and "converse" are clear. "Act inside the enclosure" needs a specification. "Act on your behalf" needs a permission system. The boundary between the creature's resources and the human's resources needs to be explicit.

## References

The questions draw on the sources in [references.md](references.md).

# The Exploration Policy

- **Status:** Active theory. Need-driven and curiosity-driven exploration.
- **Last updated:** 2026-12-04

## The two modes

**Need-driven exploration.** When a cortex is failing, or a drive is unmet, the soma explores to fix the problem. It is urgent, focused, and error-driven.

**Curiosity-driven exploration.** When nothing is wrong, the soma explores to discover unknown things. It is free, open-ended, and novelty-driven.

## The safety constraint

Both modes are bounded: do not destroy the soma's body (the vivarium) or the world. This is a hard constraint, not a preference.

## The transition rule

Need overrides curiosity. When a cortex fails, curiosity pauses and repair takes priority. When repair succeeds, curiosity resumes.

## Carefulness in curiosity mode

Curiosity explores the unknown, so it must be more careful. Probe with reversible, low-cost actions first. No irreversible risks. Stay inside the safe set.

## A simple formalization

The soma's policy chooses an action `a` in state `s` to maximize:

```
NeedValue(s, a)   when need is high
InfoGain(s, a)    when need is low
```

subject to:

```
Safety(s, a) = true
```

This is the active-inference shape: pragmatic value when need is high, epistemic value when need is low, and a viability constraint on both (Friston, 2010; Aubin, 1991; Ames, Xu, Grizzle, & Tabuada, 2014).

## The answer to question 1

"Observe or act" is a question about the soma's organs and its world, not about the chat cortex. The autonomy is a property of the soma-world fit, not a global toggle. The homeostat's policy decides when to act.

A soma without a chat cortex still has the homeostat, the other organs, and the world. It still senses, expresses, and acts. It is a whole organism with a different body plan.

## The research it connects to

- **Safe exploration.** The agent should avoid irreversible harm (Amodei et al., 2016).
- **Active inference.** Expected free energy balances pragmatic and epistemic value (Friston, 2010).
- **Viability theory.** Survival is staying in the viable set (Aubin, 1991).
- **Control barrier functions.** The safety constraint keeps the state in the safe set (Ames et al., 2014).
- **Intrinsic motivation.** Curiosity and competence are drives, not scores (Oudeyer & Kaplan, 2007; Schmidhuber, 2010).
- **Developmental robotics.** Safe self-exploration is the model (Lungarella, Metta, Pfeifer, & Sandini, 2003).
- **Novelty search.** Exploring the unknown can produce breakthroughs that objective-driven search misses (Lehman & Stanley, 2011; Stanley & Lehman, 2015).

## References

See [references.md](references.md).

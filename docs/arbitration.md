# Arbitration, Vetoes, and Audit

**Status:** Design sketch.

## The arbitration problem

Three tiers of control (reflex, instinct, cortex) can propose actions at the same time. The system needs a rule for who wins.

**Rule:** Reflex > instinct > cortex, with the homeostat as the survival authority over all three.

- Reflexes preempt the queue, always. They are time-bounded and logged.
- Instincts preempt non-critical cortex intentions.
- The homeostat can veto any proposal that threatens survival-critical variables.

## The veto

The veto is the homeostat's power to reject a cortex proposal. It is necessary because organs do not overrule the organism: a model's conversational agenda must not be able to override the creature's continued existence.

But a veto that cannot be inspected is worse than no veto, because it becomes an unaccountable power source that silently shapes behavior.

**Rule:** Every veto is logged with:

- The drive that fired.
- The proposal that was rejected.
- The threshold that was crossed.
- The timestamp and world version.

A veto you cannot audit is just a bug with authority.

## The general rule

The veto is one instance of a general rule: **anything that biases action is logged with its inputs.** That includes:

- Vetoes.
- Salience gate decisions.
- Engagement weighting (if the creature is rewarded for being interesting to the human).
- Drive thresholds and their changes.
- Routine compilation and decompilation events.

Unauditable shaping forces are indistinguishable from bugs until they are expensive.

## The repair supervisor

The homeostat is also the repair supervisor. When a cortex is incompatible with the world, the homeostat detects the errors, the soma diagnoses the cortex, and the repair loop takes over:

1. Detect.
2. Diagnose.
3. Isolate.
4. Replace.
5. Test.
6. Learn.

See [repair-loop.md](repair-loop.md).

The arbitration rule still holds during repair. Reflexes preempt. Survival-critical instincts preempt non-critical cortex intentions. The homeostat can veto any proposal that threatens survival. The repair loop must not become an unaccountable power: every isolation, replacement, and restoration is logged.

## Failure semantics per tier

| Event | Meaning | Response |
|---|---|---|
| Reflex fires | Survival-critical action | Execute, log, continue |
| Instinct overrides cortex | Drive-critical behavior | Log, continue |
| Veto fires | Cortex proposal rejected | Log, keep the creature alive, re-deliberate if needed |
| Routine fails | Skill mismatch | Log, escalate to cortex, possibly decompile |
| Cortex timeout | Organ failure | Degrade to reactive behavior, retry or swap |

## References

Dolan and Dayan (2013); Daw, Niv, and Dayan (2005); Amodei et al. (2016). Full entries in [references.md](references.md).

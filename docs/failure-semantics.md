# Failure Semantics

**Status:** Design sketch. The naming is the specification.

## Three names, three failure domains

| Sentence | Meaning | Response |
|---|---|---|
| "The vivarium crashed" | Infrastructure failure | Restart the enclosure; the soma may be recoverable |
| "Soma exited at 04:12, budget exhausted" | The creature died | A real event with a real cause; not a euphemism |
| "The cortex timed out" | An organ failed | Degrade to reactive behavior; retry or swap |

Before this vocabulary, all three collapse into "the agent broke." Now logs, alerts, and runbooks can distinguish them.

## Why this matters

The two-clock design makes attribution hard: a behavior can originate in the fast loop, the slow loop, or their interaction. Distinct failure semantics are the first step toward debugging distributed cognition.

## Degradation ladder

When the cortex is unavailable:

1. **Reflexes** keep working (they never depended on it).
2. **Instincts** keep working.
3. **Procedural routines** keep working (they were compiled to run without it).
4. **New deliberation** stops; the creature runs on its existing repertoire.
5. The human is notified that the creature is "thinking less" — not that it is dead.

## Budget exhaustion

The creature has a metabolic budget: tokens, calls, wall-clock, disk. Exhaustion is a real event, not an error to hide. The design should specify:

- What happens at low budget (reduce heartbeat frequency, shrink the moment).
- What happens at zero budget (the creature survives on reflexes and routines; the cortex sleeps).
- What the human sees (a status line, not a stack trace).

## Observability

Every slow-loop call is logged with:

- Trigger reason.
- The moment as built.
- The intention returned.
- The actions enqueued.
- The world version.
- The cost.

This is the minimum trace needed to debug the system.

## References

Amodei et al. (2016); Russell and Norvig (2020). Full entries in [references.md](references.md).

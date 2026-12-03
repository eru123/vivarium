# Failure Semantics

- **Status:** Design sketch.
- **Last updated:** 2026-12-04

## The names, the failure domains

| Sentence | Meaning | Response |
|---|---|---|
| "The vivarium crashed" | The app failed | Restart the vivarium; the soma may be recoverable |
| "Soma exited at 04:12, budget exhausted" | The soma died | A real event with a real cause; not a euphemism |
| "The cortex timed out" | An organ failed | Degrade to reactive behavior; retry or swap |
| "The cortex is incompatible" | An organ does not match the world | Archive it; repair; replace it |

Before this vocabulary, all four collapse into "the agent broke." Now logs, alerts, and runbooks can distinguish them.

## The repair loop

When a cortex is incompatible with the world, the soma repairs it:

1. **Detect.** The cortex acts; the world responds with errors; the homeostat sees the prediction error.
2. **Diagnose.** The soma identifies which cortex is incompatible.
3. **Isolate.** The soma deactivates or archives the failing cortex.
4. **Replace.** The soma installs or grows a cortex suited to the world.
5. **Test.** The new cortex acts; the world provides feedback.
6. **Learn.** The soma updates its memory and skills; the homeostat updates its model.

See [repair-loop.md](repair-loop.md).

## Why this matters

The many-cortex design makes attribution hard: a behavior can originate in any cortex, the homeostat, or their interaction. Distinct failure semantics are the first step toward debugging a distributed organism.

## Degradation ladder

When a cortex is unavailable:

1. **Reflexes** keep working (they never depended on it).
2. **Instincts** keep working.
3. **Procedural routines** keep working (they were compiled to run without the cortex).
4. **New deliberation** stops; the soma runs on its existing repertoire.
5. The human is notified that the soma is "thinking less", not that it is dead.

## Budget exhaustion

The soma has a metabolic budget: tokens, calls, wall-clock, disk. Exhaustion is a real event, not an error to hide. The design should specify:

- What happens at low budget (reduce heartbeat frequency, shrink the moment).
- What happens at zero budget (the soma survives on reflexes and routines; the cortexes sleep).
- What the human sees (a status line, not a stack trace).

## Observability

Every slow-loop call and every repair is logged with:

- Trigger reason.
- The moment as built.
- The intention returned.
- The actions enqueued.
- The world version.
- The cost.
- The repair step.

This is the minimum trace needed to debug the system.

## References

Amodei et al. (2016); Russell and Norvig (2020); Kephart and Chess (2003). Full entries in [references.md](references.md).

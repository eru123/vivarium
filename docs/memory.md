# Memory: Episodic, Semantic, Procedural

**Status:** Design sketch.

## Three memory types

The creature needs three kinds of memory, distinguished by what they store and how they are used:

| Type | Stores | Written by | Read by | Consolidation |
|---|---|---|---|---|
| Episodic | What happened, when, with what salience | Fast loop | Slow loop, consolidation | Salience-weighted; decays |
| Semantic | What is true, generalized | Cortex (reflection) | Cortex, moment assembly | Episodic → semantic via reflection |
| Procedural | What to do, compiled | Compilation from repeated intentions | Fast loop | Episodic → procedural via repetition |

## Episodic memory

The fast loop writes episodic records continuously:

- Timestamp and tick.
- Salient events (filtered by the salience gate).
- Drive states.
- Actions taken and their outcomes.
- Prediction errors.

Episodic memory is a firehose. Without salience weighting and consolidation, it becomes noise. The buffer should be bounded, with older low-salience records decaying.

## Semantic memory

The cortex consolidates episodic memory into semantic knowledge during reflection:

- Recurring patterns become facts.
- Repeated sequences become candidates for procedural compilation.
- Goals and their outcomes become a history of what works.

Semantic memory is what makes the creature's "beliefs" persist across model calls without carrying raw episodes in context.

## Procedural memory

Procedural memory stores compiled routines — action sequences with trigger conditions, expected outcomes, and success counters. See [procedural-layer.md](procedural-layer.md).

The consolidation flow is bidirectional:

- **Episodic → procedural:** repetition compiles a sequence into a routine.
- **Procedural → episodic:** when a routine fails, the failure becomes a salient episode and may trigger decompilation.

## The moment

"The moment" is the slow loop's context object. It is assembled from:

- Current drive states.
- Salient recent events.
- Active goals and their status.
- Retrieved semantic and procedural memories relevant to the current situation.
- `world_version` and `built_at`.

The moment is the creature's answer to "what is it like to be me right now?" — as much as an engineering artifact can be. Its assembly is at least as important as the model that consumes it.

## Forgetting

Forgetting is a feature. A creature that remembers everything drowns in noise. The design should specify:

- What decays (low-salience episodes).
- What is never forgotten (survival-critical events, identity-defining facts).
- What is summarized rather than stored.

## References

McClelland, McNaughton, and O'Reilly (1995); Squire (2004); Park et al. (2023); Shinn et al. (2023). Full entries in [references.md](references.md).

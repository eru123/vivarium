# Glossary

**Status:** Living document.

- **Action contract:** The typed, validatable interface between the slow loop's intentions and the fast loop's execution.
- **Action queue:** The first-class object holding pending actions, with TTLs, invalidation conditions, and world versions.
- **Cortex:** The LLM organ. Hot-swappable. Responsible for goals, novelty handling, teaching, and reflection.
- **Compilation:** The process by which repeated deliberate intentions become procedural routines that run without the cortex.
- **Decompilation:** The process by which a failing routine is escalated back to the cortex.
- **Drive:** A homeostatic variable with a bound; behavior is the maintenance of the bound.
- **Enclosure:** The vivarium; the permission boundary between the creature's resources and the human's.
- **Episodic memory:** Records of what happened, when, with what salience.
- **Fast loop:** The ≈10 Hz loop that owns the body: homeostasis, world interaction, prediction error, episodic memory.
- **Homeostat:** The drive system; the survival authority.
- **Instinct:** An unlearned, drive-linked behavior; one of the expressive primitives.
- **The moment:** The versioned snapshot of drives, salient events, goals, and memories that the cortex receives.
- **Procedural memory:** Compiled routines with trigger conditions and expected outcomes.
- **Reflex:** A fixed, unlearned stimulus→action; survival-critical; preempts the queue.
- **Salience gate:** The filter that decides whether a surprise is worth a cortex call.
- **Semantic memory:** Consolidated knowledge about what is true.
- **Slow loop:** The LLM-driven loop that owns deliberation.
- **Soma:** The persistent process; the creature.
- **Trace:** The log of every slow-loop call: trigger reason, moment, intention, actions, version, cost.
- **Veto:** The homeostat's power to reject a cortex proposal that threatens survival-critical variables. Logged.
- **Vivarium:** The app/enclosure; the thing you run.
- **World:** The environment the creature acts on.
- **World version:** A monotonically increasing identifier for the state of the world at a point in time.

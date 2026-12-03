# The Repair Loop

- **Status:** Active theory. The compatibility boundary and self-repair.
- **Last updated:** 2026-12-04

## The compatibility boundary

A cortex is built for a world. If the world does not match the cortex's assumptions, the cortex produces errors. A cortex built for Windows on a Linux world is incompatible.

The boundary is not declared by the vivarium. It is discovered by the soma through probing.

## The repair loop

1. **Detect.** The cortex acts; the world responds with errors; the homeostat sees the prediction error.
2. **Diagnose.** The soma identifies which cortex is incompatible.
3. **Isolate.** The soma deactivates or archives the failing cortex.
4. **Replace.** The soma installs or grows a cortex suited to the world.
5. **Test.** The new cortex acts; the world provides feedback.
6. **Learn.** The soma updates its memory and skills; the homeostat updates its model.

## The driver analogy

- The cortex is the driver.
- The world is the platform.
- The vivarium is the app.
- The soma is the kernel.
- The homeostat is the error handler and self-healing layer.

Autonomic computing named this pattern: self-configuring, self-healing, self-optimizing, self-protecting (Kephart & Chess, 2003).

## The organ lifecycle

- **Create.** The soma grows or installs a new cortex.
- **Activate.** The cortex starts working.
- **Archive.** The soma deactivates the cortex and stores it.
- **Restore.** The soma reactivates an archived cortex.
- **Replace.** The soma archives the old cortex and activates a new one.

The archive preserves the old organs and their skills.

## The git checkpoint

The data home is a local git repository. The soma commits at safe points: after a successful task, after a repair, before a risky change. If a repair makes things worse, the soma can revert to the previous commit and try a different replacement.

The git history is the soma's memory of its own state changes. It is the audit trail for the repair loop.

## The unknown-cortex problem

The soma does not know in advance which cortexes it has or needs. It must discover them through probing, errors, and needs. This is the hardest part of the model.

The discovery process:

1. **Probe.** The soma tries an action through the vivarium.
2. **Observe.** The world responds with success, error, or something unexpected.
3. **Detect.** The homeostat sees the prediction error or the novelty.
4. **Model.** The soma updates its model of what the world affords.
5. **Reconfigure.** If a cortex is incompatible, the soma archives or replaces it.
6. **Breakthrough.** The soma discovers a capability it did not have before.

## The research it connects to

- **Autonomic computing.** Self-configuring, self-healing, self-optimizing, self-protecting (Kephart & Chess, 2003).
- **Fault-tolerant computing.** Detect, isolate, recover.
- **Model-based diagnosis.** Identify the faulty component from observed behavior.
- **Neuroplasticity.** The brain reorganizes itself after an injury or a new skill.
- **Developmental robotics.** The robot learns its body through self-exploration (Lungarella, Metta, Pfeifer, & Sandini, 2003).

## References

See [references.md](references.md).

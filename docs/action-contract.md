# The Action Contract

**Status:** The #1 design priority. Not yet specified to implementable detail.

## Why it matters

The action contract is the interface between deliberation and execution. It is where the architecture either works or dies. The fast loop needs typed, validatable actions; the cortex produces open-textured intentions. The contract is the translation layer, and it must be explicit.

## Requirements

### 1. Typed primitives

The contract defines a small vocabulary of action primitives:

- `approach(target)`
- `avoid(target)`
- `attend(target)`
- `persist(action)`
- `abort(action)`
- `idle(duration)`

Plus world-specific primitives (file, process, network) depending on embodiment.

### 2. Preconditions and effects

Every primitive declares:

- **Preconditions:** what must be true for the action to be executable.
- **Effects:** what the action changes.
- **Cost:** expected resource consumption.
- **Reversibility:** whether the action can be undone.

### 3. TTL and invalidation

Every queue entry carries:

- A time-to-live.
- Invalidation conditions (for example, "drop if target disappears").
- The `world_version` it was formed against.

### 4. Preemption policy

- Reflexes preempt the queue, always.
- Survival-critical instincts preempt non-critical cortex intentions.
- Cortex intentions do not preempt reflexes.

### 5. Goals, not micromanagement

The cortex emits **goals**, selections among the primitive vocabulary, not motion-level scripts. Routines (see [procedural-layer.md](procedural-layer.md)) expand goals into action sequences inside the fast loop. This keeps the contract small and the cortex's job bounded.

### 6. Validation before enqueueing

The fast loop validates every incoming intention:

- Are the primitives known?
- Are the preconditions satisfiable?
- Is the version current?
- Is the cost within budget?
- Does the homeostat veto it?

Invalid intentions are rejected and logged.

## Multi-cortex coordination

The action contract is not only between the slow loop and the fast loop. It is between every cortex and the soma and world.

- Each cortex declares what it needs: platform, APIs, protocols, resources.
- The soma discovers what the world provides: files, processes, permissions, services.
- The contract mediates: a cortex can only act where its requirements match the world's affordances.
- The contract is modality-agnostic. A log reader, a file writer, and a chat cortex all use the same contract. No cortex is privileged.
- The safety barrier applies to every cortex. A cortex cannot take an irreversible action without a grant.

This is the joint where the soma's many organs become one organism.

## Non-retrofittable

The action contract is the one part of the system that cannot be easily changed later. It shapes the fast loop, the slow loop, the trace, and the memory design. Build it first.

## References

Russell and Norvig (2020); Yao et al. (2023); Schick et al. (2023); Sumers et al. (2023). Full entries in [references.md](references.md).

# 0008: Vivarium and SOMA naming

- **ID:** 0008
- **Date:** 2026-12-03T18:23:45+08:00
- **Status:** Accepted
- **Scope:** project vocabulary
- **Deciders:** Jericho Aquino (project owner)
- **References:** [naming.md](../naming.md)

## Context

A name confesses what you think you built. "Assistant" confesses a tool. "Companion" confesses a product. The project wanted a name that names the conditions without promising a creature.

## Decision

Vivarium for the app and the enclosure. SOMA for the persistent process inside it. Cortex for the LLM organ, world for the environment, homeostat for the drives, episodic and consolidation for memory.

## Rationale

The pairing is honest: the app is the enclosure, the thing inside is the creature. It gives three failure domains: vivarium crashed, soma died, cortex timed out. The vocabulary enforces the roles.

## Alternatives considered

- SOMA alone. Slightly clinical.
- Homeostat. Reads as a lab instrument.
- Anima, Autopoiesis, Zoe, Telos, Daimon. Each overpromises or is unsayable.
- AI, Assistant, Buddy, Friend, Mind. Pre-answer the question the project is built to ask.

## Consequences

The vocabulary becomes a design constraint. Use it consistently in code, logs, and runbooks.

## Implementation notes

Do not collapse the names into "the agent". Keep the three failure domains distinct.

## Revisit when

The project's scope changes.

## Related decisions

[0007](0007-embodiment-virtual-pet.md), [0009](0009-documentation-contract.md)

# 0007: Virtual pet on a real machine

- **ID:** 0007
- **Date:** 2026-12-03T18:23:45+08:00
- **Status:** Accepted
- **Scope:** embodiment, world
- **Deciders:** Jericho Aquino (project owner)
- **References:** [embodiment.md](../embodiment.md)

## Context

The project considered a game NPC, a robot, a software agent, and a virtual pet on a real machine. The choice determines the stakes, the iteration loop, and the human relationship.

## Decision

A virtual pet that lives on a real machine. The world is the computer: real files, processes, disk, network, budget. The stakes are real: the process can be killed, the budget can run out. The enclosure is the permission boundary.

## Rationale

Real stakes without hardware. Fast iteration. A real human relationship, which is the only part of life that can be verified from outside. The thin world forces the character to live in behavior.

## Alternatives considered

- Game NPC. Richest world, but every stake is simulated.
- Robot. Most honest, worst iteration loop.
- Software agent. Already exists; no creature.

## Consequences

Thin world. The social channel carries most of the interest. Needs a permission system for acting outside the enclosure.

## Implementation notes

v1 builds observe, converse, and act inside. Act outside is a capability grant, not a v1 feature.

## Revisit when

The thin world proves insufficient for character, or the permission model fails.

## Related decisions

[0001](0001-llm-as-organ.md), [0008](0008-naming-and-vocabulary.md)

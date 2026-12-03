# 0025: The wake-up and busy-exemption lifecycle

- **ID:** 0025
- **Date:** 2026-12-04T02:30:00+08:00
- **Status:** Accepted
- **Scope:** soma lifecycle
- **Deciders:** Jericho Aquino (project owner)
- **References:** [process-model.md](../process-model.md), [ontology.md](../ontology.md)

## Context

ADR 0018 says the soma is killed when the last vivarium disconnects. But a vivarium can crash mid-task, and the soma should finish its work. The soma also needs a wake-up call so it does not run idle.

## Decision

- A vivarium must call the soma to wake it up.
- The soma auto-exits when no vivarium is alive, unless it has work in progress.
- If it has work, it continues until the work is done, then saves and exits.
- A force stop exits immediately.

This refines ADR 0018. The vivarium dependency and the one-to-many relationship remain in force. Only the termination rule changes.

## Rationale

The busy exemption protects the soma from a vivarium crash. The wake-up call keeps the soma from running idle. The force stop gives the user control.

## Alternatives considered

- **Always kill on last disconnect.** Rejected: loses work when a vivarium crashes.
- **Always keep running.** Rejected: idle soma, no purpose.
- **Never force stop.** Rejected: no user control.

## Consequences

The soma needs a work-in-progress tracker. The SDK needs a wake-up call. The soma needs a save-on-exit and a force-stop command. The lifecycle is: dormant, waking, running, busy, saving.

## Implementation notes

- The soma tracks active tasks and cortex work.
- The last disconnect triggers a check: if work, continue; if not, save and exit.
- The force stop is a CLI command.
- The work tracker must be reliable; if it is wrong, the soma either dies too soon or runs too long.

## Revisit when

The work tracker becomes unreliable, or the busy state never ends.

## Related decisions

[0018](0018-vivarium-dependency-and-one-to-many.md), [0019](0019-singleton-soma-and-vivarium-sdk.md), [0020](0020-soma-d-data-home-and-git-backed-state.md)

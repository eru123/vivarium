# 0020: The ~/.soma-d data home and the git-backed state

- **ID:** 0020
- **Date:** 2026-12-04T02:00:00+08:00
- **Status:** Accepted
- **Scope:** data home, persistence, portability
- **Deciders:** Jericho Aquino (project owner)
- **References:** [architecture.md](../architecture.md), [process-model.md](../process-model.md)

## Context

The soma needs a single place for its data, config, cortexes, and installation. It needs to be portable, recoverable, and able to revert to a point in time.

## Decision

- The data home is `~/.soma-d` on Windows, macOS, and Linux.
- It contains config, cortexes, data, logs, state, and the git repository.
- It is a local git repository. The soma commits at checkpoints and can revert to a previous commit.
- Some data is tracked; some data is gitignored.

## Rationale

The user profile directory is the natural place for per-user data. Git gives versioning, backup, and revert. The gitignore separates the persistent state from the ephemeral data. The directory is portable: copy it or clone it.

## Alternatives considered

- **A database only.** Rejected: no versioning of code and config.
- **A directory without git.** Rejected: no revert, no checkpoint.
- **A cloud store.** Rejected: local-first, privacy, offline.

## Consequences

The soma must initialize the git repo on first run. The soma must define the gitignore policy. The soma must commit at safe points. The data home is the unit of portability.

## Implementation notes

- **Tracked:** config, cortexes, memory, skills, repair history.
- **Ignored:** secrets, logs, caches, models, embeddings, socket files, PID files, lock files, environment-specific paths.
- The soma uses git through a subprocess or a Python git library.
- The soma commits after a successful task, after a repair, and before a risky change.

## Revisit when

The git repository grows too large, or the gitignore policy is wrong.

## Related decisions

[0017](0017-process-model.md), [0018](0018-vivarium-dependency-and-one-to-many.md), [0019](0019-singleton-soma-and-vivarium-sdk.md)

# 0023: The installer and the self-contained Python

- **ID:** 0023
- **Date:** 2026-12-04T02:30:00+08:00
- **Status:** Accepted
- **Scope:** installation, distribution
- **Deciders:** Jericho Aquino (project owner)
- **References:** [architecture.md](../architecture.md), [process-model.md](../process-model.md)

## Context

The repository is the single distributor. The installation must be simple, conflict-free, and available on Windows, macOS, and Linux.

## Decision

- The repository contains the installer scripts, the soma, the SDK, and the cortexes.
- The installer is a one-line command per platform: a shell script for macOS and Linux, a PowerShell script for Windows.
- The installer downloads its own Python into `~/.soma-d/python`. It does not use the system Python.
- The installer installs the soma into `~/.soma-d`, initializes the git repo, and sets up the PATH.
- The soma's dependencies live in a virtual environment inside `~/.soma-d`.

## Rationale

A self-contained Python avoids conflicts with the system Python and other projects. The single repository is the single distributor. The one-line install is familiar and easy to audit.

## Alternatives considered

- **System Python.** Rejected: version conflicts, permission issues, broken system tools.
- **Docker.** Rejected: too heavy for a local organism, extra runtime.
- **A package manager.** Rejected: not portable across the three platforms.

## Consequences

The installer must support three platforms and multiple architectures. The Python build must be standalone. The PATH must be set without breaking the user's shell. The installer must be idempotent.

## Implementation notes

- `install.sh` for macOS and Linux.
- `install.ps1` for Windows.
- The Python build is a standalone distribution, downloaded into `~/.soma-d/python`.
- The soma's dependencies are in `~/.soma-d/venv`.
- The binaries are in `~/.soma-d/bin`.

## Revisit when

The installer fails on a platform, or the standalone Python is not available for an architecture.

## Related decisions

[0019](0019-singleton-soma-and-vivarium-sdk.md), [0020](0020-soma-d-data-home-and-git-backed-state.md), [0021](0021-language-split-js-sdk-python-soma.md)

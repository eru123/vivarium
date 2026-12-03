# 0027: The first cortex set

- **ID:** 0027
- **Date:** 2026-12-04T03:00:00+08:00
- **Status:** Accepted
- **Scope:** cortexes, daily tasks
- **Deciders:** Jericho Aquino (project owner)
- **References:** [architecture.md](../architecture.md), [ontology.md](../ontology.md)

## Context

The soma needs cortexes for daily tasks. The cortex interface must be simple, uniform, and safe. The first set should cover the basic operations an app's ops team would do.

## Decision

The first cortex set has 18 cortexes:

- `system`: system info, health, disk, memory, processes.
- `filesystem`: list, read, write, exists, mkdir, remove. Restricted to allowed roots.
- `scheduler`: add, list, remove, run. Runs cortex methods on an interval.
- `http`: get, post, request.
- `database`: query, execute, tables. SQLite.
- `mail`: send.
- `calendar`: events, reminders, add, remove.
- `notifier`: notify, list.
- `auditor`: check, report.
- `logger`: tail, search, rotate.
- `backup`: create, list, restore.
- `cleanup`: run, preview.
- `billing`: subscriptions, add_subscription, record_payment, balance, upcoming.
- `invoicing`: create, list, mark_paid, render.
- `notes`: add, list, search.
- `documents`: create_markdown, read.
- `process`: list, start, stop, status.
- `search`: files, text.

Each cortex is a Python module with a `Cortex` subclass and a `handle` method. Methods are invoked as `<name>.<method>`. Destructive methods require `confirm: true`. The filesystem and search cortexes restrict paths to allowed roots.

## Rationale

The set covers the daily ops tasks: monitoring, files, scheduling, HTTP, database, email, calendar, notifications, auditing, logging, backup, cleanup, billing, invoicing, notes, documents, processes, and search. The interface is uniform and easy to extend. The safety boundaries prevent accidental destruction.

## Alternatives considered

- **Fewer cortexes.** Rejected: missing daily tasks.
- **More cortexes.** Rejected: over-engineering the first set.
- **No safety boundaries.** Rejected: destructive actions would be too easy.

## Consequences

The soma has 18 cortexes on first run. The cortexes share the data home. The scheduler keeps the soma alive while it has jobs. The destructive methods require confirmation. The cortex set will grow as new tasks are needed.

## Implementation notes

- `soma.cortex.Cortex` is the base class.
- `soma.cortex_manager.CortexManager` discovers and dispatches.
- Each cortex is `cortexes/<name>/cortex.py`.
- `psutil` powers the system and process cortexes.
- SQLite powers the database cortex.
- The rest uses the standard library.

## Revisit when

A cortex needs a child process for isolation, or the set grows too large to manage.

## Related decisions

[0011](0011-soma-vivarium-world-ontology.md), [0016](0016-shared-soma-integration-layer.md), [0021](0021-language-split-js-sdk-python-soma.md)

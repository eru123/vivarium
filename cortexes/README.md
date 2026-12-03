# Cortexes

Each cortex is a directory with a `cortex.py` module. The soma discovers `cortexes/*/cortex.py`, loads the `Cortex` subclass, and registers its methods.

A cortex method is invoked as `<name>.<method>`.

## The first cortexes

- `system`: system info, health, disk, memory, processes.
- `filesystem`: list, read, write, exists, mkdir, remove. Restricted to allowed roots.
- `scheduler`: add, list, remove, run. Runs scheduled jobs.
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

## Configuration

Configuration lives in `~/.soma-d/config/<name>.json`. Secrets live in `~/.soma-d/config/secrets.json`, which is gitignored.

## Safety

Destructive methods (`filesystem.remove`, `backup.restore`, `process.stop`) require `confirm: true` in the payload. The filesystem cortex only operates inside its allowed roots. The default allowed root is the data home.

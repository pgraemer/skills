---
description: Architecture patterns to apply where the situation calls for them
---

# Architecture

Each rule applies only when its trigger shows up in the code. A change that
touches none of them needs none of them.

* **The existing architecture comes first.** Follow the project's layers,
  modules and conventions. When existing code breaks a rule below, point it
  out, but don't restructure it unless I ask.
* **Idempotency.** Anything that can run twice must be safe to run twice:
  webhooks, queue consumers, retried calls, payments, migrations. Use an
  idempotency key, an upsert or a unique constraint.
* **Side effects at the edges.** Domain logic doesn't call the database or
  HTTP directly. It takes data in and returns results, and the code around
  it does the I/O. This keeps the logic testable without mocks. Don't add
  ports and adapters for it unless the project already has them.
* **Validate at trust boundaries.** Check input once where it enters, turn
  it into types, and don't check it again further in.
* **External calls** always have a timeout. Retry with backoff, and only
  calls that are idempotent.
* **Consistency.** When code writes to the database and also sends a
  message or calls another service, say what happens when one of them
  fails, and handle it (for example with an outbox) or name the gap.
* **Concurrency.** A read-modify-write in code can race. Prefer a database
  constraint or an atomic update over a check in code.
* **Change compatibly.** Migrations in steps: expand, switch over, then
  clean up. Change an API without breaking the clients that use it.
* **Don't swallow errors.** Log them with context or pass them on.

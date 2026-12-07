---
description: How I want work planned and cut into steps
---

# Planning

## Cut by process step, not by layer

Build a feature one step of the user's process at a time: the first step
works end to end (data, backend, frontend) before the next one starts.
Don't build the whole backend first and the whole frontend after it. A
layer built without its consumer guesses at what the other side needs, and
the mismatch shows up only at the end.

* **Each step is usable.** It does one thing the user can try, through the
  real interface, and it can be reviewed and merged on its own.
* **Raise it.** When a plan, a ticket or my request splits the work by
  layer ("backend first, then the frontend", one pull request per layer),
  say so before you start, and propose the process steps instead. I decide.
* **Shared groundwork is fine** when a step really needs it, such as a data
  model the first step already uses. Build only what that step needs.

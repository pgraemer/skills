---
description: Keep pull requests small enough to review
---

# Pull request size

A pull request should stay below about 400 changed lines, so a reviewer
can read it in one sitting.

* **Flag it before you write.** When you plan a change, estimate its size.
  If it will go over 400 lines, stop before writing code and propose how to
  split it into a stack of pull requests: the layers, their order, and how
  each one can be merged on its own. Cut the layers by process step, as
  `planning` says, not by backend and frontend.
* **Flag it when it grows.** If a change passes 400 lines while you work,
  say so as soon as you notice, instead of finishing it in one piece.
* **How to count.** Added plus removed lines. Lockfiles, generated files and
  snapshots don't count.
* **I decide.** Always ask. Propose the split, don't make it on your own.
  If I say the size is fine, carry on in one piece.
* **Build the stack with `gh stack`.** Once I agree to a split, create it
  as a GitHub stack with the `gh-stack` skill, one branch and pull request
  per layer. If `gh stack` is not installed, tell me to run
  `gh extension install github/gh-stack`.

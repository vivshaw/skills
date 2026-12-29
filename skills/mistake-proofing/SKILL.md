---
name: mistake-proofing
description: Use when the same regressions or review comments keep coming up, or when agents repeatedly ignore repo conventions. Find what makes the mistake easy to repeat and change the code or add an automated check to prevent it.
---

# Mistake-proofing

The operator keeps correcting agents in this repo for the same mistakes. Change the repo so the next agent can't make them.

Assume every contributor is an agent that sees only the files it opened, copies the nearest example, and takes the shortest path that compiles. Design the repo so a change that looks right from one file is right for the whole repo.

---

## Find the mistake classes

First, read recent commits, reverts, review comments, agent instruction files, and comments that explain workarounds. Group the mistakes into classes. You have found a class once a mistake has happened twice.

---

## Fix each class at the highest level that works

1. **Eliminate it with architecture.** Give each piece of state one owner and each task one supported way. Hide internals so the wrong import fails. Replace hand-synced lists with one source of truth. Delete old ways and dead code an agent would copy.
2. **Enforce it with types so the bad state can't be written.**
3. **Add a lint or other static check.** Ensure the error names the file, type, or function to use instead. If the pattern is already common, you can apply exceptions to existing uses.
4. **Test the behavior.** Fix or delete any test that still passes when the behavior it checks breaks, or that fails when only the internals change.
5. **Write docs or agent rules last, only for judgment calls.** Nothing fails when an agent skips them.

---

## Fix and prove

Then fix the most frequent classes now, with one commit each. Prove each new check fails on a real past mistake. Run the same command locally and in CI. If you must use an exception, scope it to the offending line with a reason and an expiry date.

---

## Concluding

Reply with a concise list of each class of error, with its prevalance, the level you picked, and why a higher level didn't work.

---
name: eliminating-useless-comments
description: Use when reviewing or removing code comments in a diff or a set of files. Remove redundant comments, clarify the code, and propose checks for rules that comments alone can't enforce.
---

# Eliminate useless comments

If a reader needs a comment to understand the code, what could you change to make the code clear on its own?

---

## Ask Comment Sicko for an independent review

Use the files or diff the caller supplied. Otherwise, compare the working tree with the base branch, including uncommitted changes. Use `main` if the base branch is unknown.

Spawn a subagent with that scope and the [Comment Sicko prompt](references/comment-sicko-prompt.md). Comment Sicko edits comments only. You review the diff and fix the code.

---

## Review the findings

Compare Comment Sicko's report with the diff. Undo any changes the subagent made to application code or outside the agreed scope.

- Set aside warnings about constraints for the review below. Keep or restore other comments only when you can show which exception in the prompt applies. Delete any that remain in doubt.
- Check each `MUST KILL` flag against the symbol it names. Reject the flag if the reason is wrong or the code already expresses the intended behavior clearly.
- Check for lint and TypeScript suppressions the subagent missed. If a suppression hides a real bug or disables a safety check, remove it and flag the underlying code.

---

## Fix the code

For each finding you accept, make the smallest complete change that fixes the cause. Sometimes you can delete an unused branch, drop a parameter, or call an API directly.

Remove any workarounds identified in the findings you accept. If the cause lies outside the agreed scope, fix what you can within it and report what remains.

---

## Decide how to enforce a constraint

For warnings like `do not remove`, `do not change wording`, or `talk to X before changing`, first verify what would break. Keep the comment if it explains a constraint outside your control.

Otherwise, propose the simplest way to enforce the constraint within scope. For example, if a comment says `never pass both flags`, can the type system prevent callers from doing so? A runtime check, a test, or a lint rule in CI may also work.

Wait for the user's approval before adding the check. For unattended runs and evaluations, the caller must approve the check in advance.

- With approval, add the check before deleting the comment.
- Without approval, delete the comment and report that the constraint remains unenforced. Explain any work that would require a broader scope.

---

## Report the results

Give the final deletion count and identify any comments you restored. Summarize the fixes and any reruns. List the checks you proposed and which ones you added. Call out any unenforced constraints and other work that remains.

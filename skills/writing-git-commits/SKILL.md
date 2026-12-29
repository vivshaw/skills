---
name: writing-git-commits
description: Use when preparing a Git commit, splitting a diff into atomic commits, or writing a commit message. Covers git bisect friendliness, scoped Conventional Commits, and style guidance.
---

# Writing Git commits

---

## Decide what belongs together

Use atomic commits. What would you want to revert if this change caused a regression? Put that change and its tests in one commit. If you would keep part of the diff, give it a commit of its own.

For example, suppose you extract a CSV parser and then fix how it handles quoted fields. Commit the extraction with behavior unchanged. Follow it with the fix and a regression test. Keep unrelated formatting separate, even in the same file.

Build each commit and run all project checks against that revision. A fix in your working tree can hide a failure that someone running `git bisect` will hit.

---

## Write for someone reading the history

Read `git diff --cached` before drafting the message.

Always use `technical-writing` to write the commit, then `unslopping-prose` to edit it.

Use the [Conventional Commits](https://www.conventionalcommits.org/en/v1.0.0/) format: `type(scope): subject`. Name the affected area in the scope. Start the subject with an imperative verb and say what changes. Keep the title in plain text without backticks or a final period.

If the title tells the whole story, stop there. Otherwise, leave a blank line and explain what the diff alone can't tell the reader. Use simple past for the old behavior and simple present for the new one. Markdown is fine in the body.

```text
fix(csv): preserve line breaks inside quoted fields

The importer split rows before it parsed the quotes. If a shipping
address had two lines, the line break incorrectly started a new order.

The parser now ends a row only when it reaches a line break outside
a quoted field.
```

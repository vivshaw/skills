---
name: opening-a-pr
description: Use when preparing or opening a pull request, including drafting or revising the PR title and description. Give reviewers a one-minute briefing on what changed, why, what could break, and how you verified it.
---

# Opening a PR

**General philosophy:** Keep PRs tightly scoped. Prefer five narrow PRs to one large PR. When a PR grows large, consider breaking it into a stack of several more focused PRs.

---

## Before the PR

Run `eliminating-useless-comments` on the diff before opening. If any comments remain, run `unslopping-prose` on them.

---

## Opening the PR

Write the PR title and description with `technical-writing`. Then apply `unslopping-prose` to the result.

**Titles:** Use Conventional Commit format, `type(scope): subject`, no trailing period. Type such as `feat`, `fix`, `docs`, `refactor`, `test`, `chore`, or `perf`. Scope is the area. Subject is short, imperative, and names a real symbol when relevant.

**Descriptions:** The PR body is a one-minute briefing for a reviewer who has the diff. It should explain why the PR exists, what it leaves out, what it could break, and how you proved it works. Write short, simple sentences with few identifiers. Use `##` headings in this order, and drop any section with nothing to say:

- `## Why`: the problem and approach, in 1–3 short sentences. No SHAs, rebase genealogy, or "based on main" preamble.
- `## What changed`: 1–3 short bullets. When a real symbol or path is relevant to the explanation, name it verbatim. When doing a rename or retarget, include the names of both sides.
- `## Scope`: 1–3 short items on what the PR covers and anything it deliberately leaves out (a follow-up, a known gap, &c). No symbols, paths, or file-by-file essay.
- `## Blast Radius`: 1–2 sentences on what the PR touches and why that is safe or risky.
- `## Tradeoffs` (optional): List rejected alternatives a reviewer would otherwise ask about. Skip when there was no real choice.
- `## Verification` (optional): 1–3 bullets, each a real verification attempt and its outcome. Only include unique verification you ran beyond the app's standard check suites. Never include anything that is already covered by the CI checks.

When there are UI changes, attach videos or screenshots whenever it's useful to demonstrate the change.

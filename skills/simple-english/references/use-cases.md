# Patterns for technical prose

STE properties transfer to any text where misreading is costly: one meaning per word, short sentences, condition-first commands. Each case below names the mode and the adaptations.

## Error messages and CLI output

Mode: procedural. An error message is an instruction to a reader who is in the middle of a failure.

Pattern: state what happened (simple past), state the cause if known, give the recovery command or condition if known.

> Before: Oops! Something went wrong while attempting to establish a connection. Please ensure your credentials are properly configured and try again.
> After: Connection to the database failed. The password for user `app` was not correct. Set `DB_PASSWORD` and connect again.

## Runbooks and procedures

Mode: procedural. An on-call runbook is a maintenance manual.

- Every step must be imperative. One action per step.
- Give prerequisites before use.
- Put conditions before commands
- Place warnings before risky actions.

Name the host, service, or environment when known and needed. Include expected results or recovery steps where a reader otherwise cannot tell whether to continue.

## Incident reports and postmortems

Mode: descriptive, simple past only.

Separate observed impact, timeline, suspected causes, confirmed causes, and unknowns. Use explicit times and time zones when supplied. Preserve ongoing status and uncertainty. Do not use hedges such as “may have failed”. State what is known; state "unknown" for the rest.

> Before: We have identified an issue that may have impacted some users' ability to access the service.
> After: Between 14:02 and 14:31 UTC, 12% of requests failed. A deploy at 14:00 removed the cache warmup step.

## Commit messages and PR descriptions

Mode: desscriptive. imperative subject line, descriptive body.

Use the `writing-git-commits` skill for all commits. Explain the problem and resulting behavior, then include validation and material limitations as useful. Delete empty framing such as “this PR aims to.”

## Code comments

Mode: desscriptive.

Use the `writing-comments` skill for all code comments.

## API changelogs and release notes

Mode: descriptive. One entry, one change, one sentence where possible.

Give each entry one coherent change. For breaking changes, state who is affected and the required migration. Preserve version numbers, identifiers, and compatibility boundaries.

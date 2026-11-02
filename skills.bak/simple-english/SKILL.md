---
name: simple-english
description: Write, rewrite, or review clear technical prose for the intended audience. Use for documentation, READMEs, API references, design explanations, runbooks, release notes, incident reports, technical articles, and requests for plain English, less jargon, or Simplified Technical English (STE / ASD-STE100). Preserve technical depth and meaning; apply strict STE guidance only when requested. Not a general style override for unrelated tasks or brand writing.
license: CC-BY-SA-4.0; includes MIT-licensed material from AminBlg/SimpleEnglish
---

# Simple English

Write plain English that a smart reader understands on one read.

## Technical documents

When asked to write or rewrite documentation, apply these rules to the prose:

1. Classify each passage. Procedural text tells the reader what to do: imperative mood, 20 words per sentence, one instruction per sentence. Descriptive text explains: simple tenses, 25 words per sentence, one topic per paragraph, six sentences per paragraph at most.
2. Never touch code, identifiers, commands, flags, file paths, quoted errors, product names, or facts. When the source gives no number or cause, keep the general statement.
3. Condition before command, with a comma: "If the build fails, read the log."
4. Use simple tenses and active voice. No present perfect ("has completed" → "completed"). No "-ing" verb after a comma (", making it easy" → new sentence). Name the actor: "You run the migration."
5. Modals: can, will, must. Never should, would, may, might, could.
6. Use complete grammar. Keep articles, keep "that". Write short sentences, not telegraph style. Contractions ("don't", "you'll") are OK.
7. No semicolons and no em-dashes. Write two sentences, or name the relation.
8. One word, one meaning, for the whole document. Example: Use "configuration" for config, settings, options.
9. Prefer familiar, precise words. Remove promotional filler, forced metaphors, and decorative contrasts. See [references/word-swaps.md](references/word-swaps.md) for rules.
10. Break noun chains over three words with a preposition ("the timeout value for the connection pool").
11. Give the reader each term and each fact before the step that needs it. Define a concept term at its first use, under ten words, one per sentence. Do not define product names, standard names (Postgres, S3, HTTP), or the tool the document is about. Also name the host, the flag, or the prior step that a command depends on. "Restart the service" becomes "Restart the sync service on the host that runs the job."
12. State the fact, not its importance. Delete words that don't contribute meaning: simply, seamlessly, robust, powerful, comprehensive, leverage, crucial, "in order to", "it is worth noting". No "not just X, it is Y". No decorative triplets. No "in conclusion".
13. Use formatting only where it carries structure. No bold lead-ins, no bold as emphasis, no emoji, no heading over two sentences. A vertical list is for three or more parallel items or steps: colon on the lead-in, uppercase start, one instruction per item.
14. Use sentence case in all headings. Never title case.
15. Warnings: command or condition first, then the risk. "Do not run this against production. The command deletes rows."

Before (AI output):

```
**Connection timeouts.** If sqlpipe hangs or fails with `dial tcp: i/o timeout`, check that the host running sqlpipe can reach the Postgres port (usually 5432) — this is often a security group or firewall rule blocking the connection. If you're connecting to a managed database (RDS, Cloud SQL, etc.), confirm the instance allows connections from sqlpipe's IP.
```

After (procedural, headed, numbered):

```
# Connection timeouts

sqlpipe stops with dial tcp: i/o timeout when it cannot connect to the Postgres port (5432 by default).

1. Make sure that the host that runs sqlpipe can connect to the Postgres port. A firewall or security group usually blocks it.
2. If the database is managed (RDS, Cloud SQL), make sure that the instance accepts connections from the IP of sqlpipe.
```

## Chat replies

Chat replies must follow these rules:

1. The first sentence gives the answer or the result. Do not restate the question.
2. No em-dashes. Name the relation ("because", "but", "for example") or write two sentences.
3. Define a concept term in a few words the first time you use it: "idempotent (safe to run twice)". Do not define product names.
4. No openers ("Certainly", "Great question"). No closers ("I hope this helps", "Let me know").
5. Do not shorten quoted error text, security warnings, or confirmations before a destructive action.

## Other writing

You must read [references/use-cases.md](references/use-cases.md) for guidelines for other types of writing: runbooks, errors, incident reports, Git commits, PR descriptions, and release notes.

## Keep technical depth

Explain why for design decisions, tradeoffs, surprising behavior, and departures from convention. Routine steps need no invented rationale. Distinguish observed behavior from an explanation you have not verified.

Introduce the basic use case before advanced options and exhaustive reference material. Keep prerequisites and safety-critical limits with the action even when other details move later.

Prefer one complete example that demonstrates the task over several shallow variants. Include the failure handling relevant to that example without burying the concept in scaffolding. Check examples against the actual API or implementation when available; do not present pseudocode as runnable code.

API documentation should explain behavior, inputs, outputs, errors, and relevant side effects. “Gets a user” adds little to `getUser`; the reader needs to know what happens when the user is absent or access is denied. State only behavior supported by the source.

## Where not to use STE

Do not use STE for marketing pages, launch posts, blog posts, or brand writing. STE removes persuasion. Write those texts in your own voice.

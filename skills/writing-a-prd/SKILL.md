---
name: writing-a-prd
description: Turn a product or feature idea into a product requirements document (PRD). Explain who needs it and why, prioritize what it must do, and specify how to verify each requirement.
disable-model-invocation: true
---

# Writing a PRD

Write a product requirements document (PRD) that establishes what we're building, who it's for, why it matters, and how we'll know it succeeds.

Capture what our product should do in written requirements. Number each requirement and assign it a priority. Whenever possible, state what the product must do and how to verify it in the requirement. Here's a great example:

> 7.3 The headphones shall play audio without interruption during a vibration test that sweeps from 20 to 2,000 Hz for one hour along each of three axes. (P8)

Describe the proposed approach at a high level, including just enough detail for readers to judge whether it can meet the requirements. If the PRD runs past a few pages, check for implementation details you can cut. Save architecture diagrams, component lists, and schedules for planning.

---

## Create the file

Copy the [PRD template](references/prd-template.md) to the appropriate path.

- `specs/PRD.md` for the whole product.
- `specs/PRD.{slug}.md` for an individual feature.

Choose a short, lowercase, hyphenated slug. Imagine browsing the `specs/` directory six months from now. Could you tell which feature this document describes without opening it? Prefer `invoice-export` over `export` or `inv-exp`.

Follow the below instructinos to fill in the template, remove all HTML comments as you go.

---

## Structure

| Section | Content |
|---|---|
| Context | Why this? Why now? What's wrong with the status quo? |
| Objectives | What does success looks like? Make it measurable when possible. |
| Use Cases | Two or three narratives demonstrating the purpose, with named people in concrete situations. |
| Requirements | The core of the document. Numbered, prioritized, binding commitments that spec out the product. |
| Approach | The shape of the proposed solution, at a high leevl. Leave out implementation details. Include any decisions already settled. |
| Open Questions | Anything left open that we'll need to answer along the way. |
| Glossary | Domain terms and third-party concepts a reader will need. |

---

## Requirements

**Use "shall" for commitments.** This language is deliberately formal, to make it obvious each time you're committing to a goal.

**Group related requirements under a numbered heading.** Number each requirement within its group.

```markdown
### 1. Search

1.1 Users shall be able to find documents by title or contents. (P10)
```

**Whenever possible, quantify the target.** Numeric targets are preferable to vibes-based goals.

**State how to test the target, if it's not obvious.** Specify under what conditions it must pass the test.

**Break broad goals into measurable requirements.** For example, "good search" might mean multiple independent goals: fast responses, and relevant results. Specify a target for each.

```markdown
1.2 Search shall return results within 300 ms at p95, measured over 1,000 queries against a library of 100,000 documents. (P8)

1.3 Across 500 benchmark queries with known target documents, search shall rank the target in the top five at least 90% of the time. (P9)
```

**Security needs are first-class citizens.** Things like authorization and access control should be included as requirements.

```markdown
1.4 Search results shall never reveal the existence of documents the user lacks permission to read. (P10)
```

**Cover failure cases.** For each capability, ask what can go wrong, what the user experiences when it does, and how they recover.

```markdown
1.5 If a search times out, users shall receive an explicit timeout message within 5 seconds, and be able to retry without re-entering their query. (P7)
```

**Include external contracts.** If another system depends on a specific interface or behavior, state what it relies on in Requirements.

```markdown
1.6 External services shall be able to link to saved searches, which shall remain valid across product upgrades. (P8)
```

### Priorities

Assign each requirement a priority from P1 to P10. If you have to cut scope, start with the lowest numbers.

| Priority | If the requirement is still unmet at release time |
|---|---|
| P10 | Delay the release. |
| P7-P9 | Ship only if the team understands and accepts the consequences. |
| P4-P6 | Defer it to a later release if time runs short. |
| P1-P3 | Drop it first. |

If nearly everything is P10, reconsider each requirement on its own. Would you delay the release if this were the only thing missing?

### Requirements versus implementation details

Only include requirements, not implementation details. Could the team change this detail and still meet every user's needs and every external contract? If so, leave it out of Requirements.

| Requirement | Implementation details |
|---|---|
| 1.1 Find documents by title or contents | Build a full-text index. |
| 1.2 Return results within 300 ms at p95 | Cache frequent queries. |
| 1.3 Rank the target in the top five for at least 90% of benchmark queries | Rank documents by similarity to the query using semantic embeddings. |

---

## Write the supporting sections

### Context

Describe who has the problem and why it matters now. Concrete beats abstract. Cite a recent incident, a customer complaint, or a trend that explains why the work is worth doing.

### Objectives

What's our goal? What will users be able to do better? When you have data, make it measurable. Give the current value and the target. For example, "Reduce the median time it takes a support agent to find the right article from two minutes to 30 seconds."

### Use cases

Write two or three scenarios, one paragraph each. Give each person a name, a role, and a task. Describe what gets in the way today and how the product helps them finish.

Then read each scenario against the requirements. Could the product meet every requirement and still leave this person stuck?

### Approach

Explain in a few paragraphs how the team can meet the requirements. Record the decisions the team has made, including which alternatives it ruled out and why. Leave phases, file paths, and task lists for implementation planning.

### Open questions

List decisions the team still needs to make. Be specific enough that the answer would change the spec. For example, "When someone opens a saved search, should they see the original results or the latest matches?" Omit this section if nothing remains open.

### Glossary

Define unfamiliar domain terms and third-party concepts that readers need to understand the requirements. Include familiar words if they have a specific meaning in this product.

---

## Validate the requirements

For each requirement, think of one outcome that would pass and one that would fail. If you can't tell them apart from the wording alone, revise the requirement or ask the user what's acceptable.

Show the user the full Requirements section. Flag any targets or priorities you proposed. To check a priority, ask about a concrete tradeoff. For example, "If search took 350 ms at p95 and met every other requirement, would you delay the release?"

Ask the user to approve the requirements and priorities or tell you what to add, change, or drop. Use structured choices when available. After each revision, show what changed and ask again. The PRD is complete when the user explicitly approves the final requirements and priorities.

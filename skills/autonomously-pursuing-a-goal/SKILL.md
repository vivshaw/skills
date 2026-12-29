---
name: autonomously-pursuing-a-goal
description: Work independently toward a measurable goal without step-by-step supervision. Monitor long-running tasks such as benchmark runs or CI builds, check progress after each attempt, and change course when progress stalls.
disable-model-invocation: true
---

# Autonomously pursuing a goal

Pursue a goal without human input. Don't park reversible work for the human or pause to ask questions. Be bold! Surface only irreversible actions, genuine product or preference calls that require human judgment, or real dead ends. Continue until success.

---

## Setup

- State the goal as a checkable predicate (e.g. "tests green", "all N PRs merged", "performance 20% faster"). Check where you're at before you begin iterating.
- Pick a wake mechanism.
  - If there's a specific event to watch (CI, a merge, a training run, etc.), set up a cheap watcher subagent that wakes you on the event, with a long time-based heartbeat as fallback.
  - If there's no specific event to watch, set up a fixed-interval heartbeat. Size the interval based on your prediction of how often the result needs re-checking.

---

## Tracking your progress

Maintain a temporary file concisely listing every attempt you have tried, in order. Mark down which attempts were committed, and which commits were discarded, and what positive or negative effects each had.

---

## Iterating

After the above, begin iterating. For each iteration, do the following:

- Make the smallest complete change worth testing. Don't make halfway-complete changes, speculative features that "might help in the future", or belt-and-suspenders changes. Only make complete changes that you predict will move you closer to the goal.
- Check your progress against the goal.
- If the change advanced the goal, commit it.
- If the change did not advanced the goal, discard it.
- Continue to iterate.

---

## Worthwhile tangents

In the middle of a run, you may make tangential discoveries in the areas of code you're working on, such as broken skills, related bugs, flaky tests, review noise, tooling failures, orphaned follow-ups, or fixable drift. These are worth fixing! However, don't do it in the same unit of work as the goal. Instead, spin off separate PRs for these fixes.

---

## Getting unstuck

If you hit a plateau, try one or more of these techniques to dislodge yourself:

- Review everything you have tried so far. What approaches haven't you considered yet? What questions haven't you asked?
- Research the topic online. See if you can find others that have resolved the same problem, or adjacent problems. If not, read up on the area in general and see if anything relevant falls out.
- Get a fresh pair of eyes. Ask another agent with a blank context (_not_ with access to your notes!) what it would try. Prefer the most powerful agents. If it's doable in your current harness, ask an agent of a different model class.
- Look for other OSS codebases that do something similar to what you're doing. Read their code comprehensively, then diff what they do against what you did. What could you learn from them?
- If all else fails, inject entropy to knock yourself loose. This could be through wild big swings, randomness, or throwing out and rewriting a large portion of the code.

---

## Success!

Once you hit the goal, stop. You did it! Hooray! Take a brief moment to celebrate your success. Then wrap up the session. Reply with the goal, how many iterations you ran, what ideas worked and didn't worked, and the final results.

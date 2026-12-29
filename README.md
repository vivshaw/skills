# vivshaw/skills

`vivshaw/skills` is my personal agent skill suite. You may be surprised to discover that a) it's very lightweight, and b) it's primarily skills for writing, with few skills about workflow or code. That's on purpose! It's my belief that most workflow skills have already gotten [bitter lesson](https://en.wikipedia.org/wiki/Bitter_lesson)'d.

My philosophy in authoring this suite:

- **Skills should Just Work.** For most day-to-day tasks, you should never need to call the skills deliberately. Your agent should discover and use them automagically.
  - My only exception are the few skills that you'd deliberately want to stop your agent from calling willy-nilly, like expensive autonomous runs.
- **Keep skills harness agnostic.** I work with a lot of different tools, and I'd like this suite to work with all of them. This means no custom agents, lifecycle hooks, or references to harness internals. OpenCode, Pi, Codex, Claude Code, and all Agent Plugins clients are first-class citizens.
- **Only write skills for tasks current agents don't do by default.** Modern models and harnesses are quite powerful. They don't generally need hand-holding on coding, debugging, or planning. I use skills for out-of-distribution tasks, like making data visualizations that meet my taste, or drafting PRDs in my preferred format.
- **Obliterate slop on sight.** Slop is not just annoying to humans, it's also a leading source of [decoherence](https://maevyn.codes/decoherence) in heavily agent-driven codebases. So, tear it out at the roots. Don't let Claudish jargon, sloppy walls of text, or comment soup go kudzu mode on your repos!

## What's inside?

### Workflow

- **[mistake-proofing](skills/mistake-proofing/SKILL.md):** This skill is for deslopping patterns in code. Agents often make similar patterns of mistakes and copy-paste them around the app. So, hunt around for these recurring mistakes, fix 'em, then change the codebase to make them impossible in future. Ideally though architectural cleanup, but through other deterministic guardrails if not.
- **[autonomously-pursuing-a-goal](skills/autonomously-pursuing-a-goal/SKILL.md) (manual only):** This is my stab at a simple, harness-agnostic [autoresearch](https://github.com/karpathy/autoresearch) or [/goal](https://code.claude.com/docs/en/goal) command. If you're working in a harness that already has these tools, it's probably not useful. This is manual only because I don't want my agents randomly jumping into expensive autoresearch runs without my OK.

### Coding

- **[eliminating-useless-comments](skills/eliminating-useless-comments/SKILL.md):** Agents tend to write too many comments. (People too, sometimes!) Comments are great when they document an API boundary, or document a constraint that can't be expressed in code (historical backcompat, 3rd-party constraints, &c). Most other comments are not useful, so this skill removes them. Further, if a comment is necessary only because of something in my codebase, let's fix that code instead.

### Writing

- **[technical-writing](skills/technical-writing/SKILL.md):** Technical writing is tricky! This skill attempts to help agents get better at it. Fundamentally, this is about structuring the prose around what readers need to do or understand. The skill combines lightweight guidance from [ASD-STE100](https://en.wikipedia.org/wiki/Simplified_Technical_English), the [SAS Global English Style Guide](https://www.oreilly.com/library/view/the-global-english/9781599946573/), [Google developer documentation style](https://developers.google.com/style), and [Diátaxis](https://diataxis.fr/). The skill should be applied to _all_ technical writing– yes, that includes Git commits and PR descriptions!
- **[unslopping-prose](skills/unslopping-prose/SKILL.md):** AI tools have a characteristic prose voice that can be opaque or tiring to read. You know it when you see it: "It's X, not Y", "You're absolutely right", gates and seams everywhere, "The two things that matter", every list is exactly 3 items long... This skill catalogues those common bad or overused patterns and eliminates them. As above, this skill should be applied to all writing.
- **[opening-a-pr](skills/opening-a-pr/SKILL.md):** I like concise, direct pull requests that follow a standard template. PRs should lead with the "why", brief a reader with all they need to know to get up to speed in minutes, and show evidence how we know the PR had the desired result. This skill guides agents to write in that format.
- **[writing-git-commits](skills/writing-git-commits/SKILL.md):** I like a well-written and standardized Git commit history so that future history spelunking or `git bisect` go smoothly. For this reason, I prefer atomic commits, [Conventional Commits](https://www.conventionalcommits.org/en/v1.0.0/), and brief, direct messages.
- **[writing-a-prd](skills/writing-a-prd/SKILL.md): (manual only)** It can be illuminating to start a new project with a spec that outlines what you hope to accomplish. I find a high-level, user-focused format like a PRD is best. Further, writing out clear requirements, with specified priorities, and methods to verify them, can really help you know what you need to do, and judge when you succeeded. This skill guides agents through my preferred lightweight template and style. This is manual only because agents tend to get _way_ too spec-happy, and [I'm not a big believer in markdown-heavy spec driven development](https://syntax.fm/show/1064/stop-writing-markdown-for-your-ai/transcript).

### Data

- **[visualizing-data](skills/visualizing-data/SKILL.md):** High quality dataviz is a massive differentiator for a wide variety of tasks. Agents are already pretty good at it! Buuut, they tend to have a very generic, "Claude built this" sort of style, and they don't always use the more direct, concise visualizations to tell the data story you're trying to tell. This skill instructs agents to follow my own opinionated dataviz workflow instead. It also includes a bundled mini design system, to give all visualizations a united look & feel. Check out [the style guide](./skills/visualizing-data/assets/style-guide.html) to see how that looks.

## Install

### OpenCode

In OpenCode v2, add the npm package to the `plugins` array in `opencode.json`:

```json
{
  "$schema": "https://opencode.ai/config.json",
  "plugins": ["@vivshaw/skills"]
}
```

### Pi

```bash
pi install git:github.com/vivshaw/skills
# or...
pi install npm:@vivshaw/skills
```

### Codex

```bash
codex plugin marketplace add vivshaw/skills
codex plugin add skills@vivshaw
```

### Claude Code

```text
/plugin marketplace add vivshaw/skills
/plugin install skills@vivshaw
```

### Agent Plugins

You _should_ be able to install this repo with any harness that supports the [Agent Plugins](https://agent-plugins.org/) format, though I'm sure the details differ from harness to harness.

## Development

See [docs/CONTRIBUTING.md](docs/CONTRIBUTING.md).

## Credits

`vivshaw/skills` is licensed under the [MIT License](LICENSE).

- Some material is adapted from Lauren Tan’s [pstack](https://github.com/cursor/plugins/tree/main/pstacks), and retains [its MIT license](LICENSE.pstack).
- The Inter typeface, bundled inside `visualizing-data`, is covered by its adjacent [SIL OFL 1.1 license](skills/visualizing-data/assets/fonts/OFL.txt).

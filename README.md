# vivshaw/skills

vivshaw/skills is a portable suite of Agent Skills for software development. It grew from [obra/superpowers](https://github.com/obra/superpowers) and [ed3dai/ed3d-plugins](https://github.com/ed3dai/ed3d-plugins), with an emphasis on lightweight planning, independent review loops, clear prose, and durable project state.

## Principles

- Prefer simplicity, directness, and concision.
- Use strict typechecking, linting, formatting, and tests to rule out errors.
- Start projects with questions and write short, verifiable requirements.
- Keep project plans lightweight and use one durable progress record.
- Delegate bounded implementation and research to fresh native subagents when available.
- Have a different context review work than the one that wrote it.

## Install

vivshaw/skills ships the same `skills/` tree to Agent Plugins clients, Claude Code, Codex, OpenCode, and Pi. All 21 skills are included in one install. It contains no custom agents or lifecycle hooks.

### Agent Plugins

Install this repository with any client that supports the [Agent Plugins](https://agent-plugins.org/) format.

### Claude Code

```text
/plugin marketplace add vivshaw/skills
/plugin install skills@vivshaw
```

### Codex

```bash
codex plugin marketplace add vivshaw/skills
codex plugin add skills@vivshaw
```

### OpenCode

Add the npm package to `opencode.json`:

```json
{
  "$schema": "https://opencode.ai/config.json",
  "plugin": ["@vivshaw/skills"]
}
```


### Pi

```bash
pi install git:github.com/vivshaw/skills
# or...
pi install npm:@vivshaw/skills
```

## Use

Describe the work normally: “plan this feature,” “implement this project plan,” “debug this failure,” or “review this branch.” The host discovers relevant skills from their descriptions. To get oriented, ask: “How can I use vivshaw/skills?”

The main workflow is research, plan, implement, review. The `.loam/` state directory is retained for compatibility with existing projects. Planning produces `.loam/projects/<project>/spec.md`, `plan.md`, and isolated issue files.

## Contents

- Workflow: design exploration, PRD writing, project planning, implementation, TDD, independent review, debugging, and branch completion.
- Research: codebase investigation plus internet and remote-source research.
- Coding: standards, defensive design, React, testing, comments, and commits.
- Communication: [simple-english](skills/simple-english/SKILL.md) for technical prose, plain-English rewrites, and requested STE reviews; data visualization with palette, typography, accessibility, and reference assets.

Every skill and its supporting resources live under `skills/`.

## The `.loam` directory

This directory contains all the planning materials your agent writes. It's up to you whether to commit it to git or ignore it. Personally, I would recommend ignoring it. I think the types of written material that make good project guidance for an agent are very different from the types of written material that makes good durable documentation.

## Development

See [docs/CONTRIBUTING.md](docs/CONTRIBUTING.md).

## Credits

vivshaw/skills is licensed under [CC BY-SA 4.0](LICENSE).

- Material adapted from `obra/superpowers` retains its [MIT license notice](LICENSE.superpowers).
- Material adapted from `ed3dai/ed3d-plugins` retains its [CC BY-SA 4.0 license notice](LICENSE.ed3d-plugins).
- `simple-english` consolidates and adapts [AminBlg/SimpleEnglish](https://github.com/AminBlg/SimpleEnglish) and our former technical-prose skill under CC BY-SA 4.0. The upstream [MIT license notice](LICENSE.SimpleEnglish) and [ed3d-plugins attribution](LICENSE.ed3d-plugins) are preserved.
- The bundled Inter typeface is covered by its adjacent [SIL OFL 1.1 license](skills/visualizing-data/assets/fonts/OFL.txt).

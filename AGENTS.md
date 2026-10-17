# AGENTS.md

Working guide for `vivshaw/skills`, viv shaw's portable Agent Skills package.

## What This Repo Is

vivshaw/skills is one package containing 34 skills for software development, agent authoring, project context, technical prose, and data visualization. It supports Agent Plugins clients, Claude Code, Codex, OpenCode, and Pi.

## Structure

- `skills/`: canonical skill definitions.
- `plugin.json`: portable Agent Plugins manifest.
- `.claude-plugin/`: Claude Code manifest and repository marketplace.
- `.codex-plugin/plugin.json`: Codex manifest pointing at `skills/`.
- `.agents/plugins/marketplace.json`: Codex repository marketplace.
- `opencode.js` and `package.json`: dependency-free OpenCode adapter, Pi manifest, and npm metadata.
- `tools/`: repository maintenance scripts.

## Licensing

The package is CC BY-SA 4.0. Preserve all applicable notices when importing or adapting material:

- Original content: `LICENSE`
- Material from ed3dai/ed3d-plugins: `LICENSE.ed3d-plugins`
- Material from obra/superpowers: `LICENSE.superpowers`

Preserve `skills/visualizing-data/assets/fonts/OFL.txt` for the bundled Inter typeface. Keep the README Credits section current.

Use Playwright's isolated browser for visualization checks. Never launch an installed browser binary directly; on macOS it can hand commands to the user's live session.

## Required Tooling

Use the bundled `writing-skills`, `testing-skills-with-subagents`, `writing-agent-directives`, and `managing-a-skills-package` guidance to develop vivshaw/skills.

The Python toolchain supports repository checks. See `docs/CONTRIBUTING.md`.

## Adding Skills

1. Use `writing-skills` and `testing-skills-with-subagents`.
2. Create `skills/<name>/SKILL.md` with Agent Skills-compatible `name` and `description` frontmatter.
3. Keep substantive behavior portable; isolate unavoidable host behavior in a thin adapter.
4. Use bare globally unique skill names in references.
5. Update the README contents and preserve upstream licenses.

Do not add custom agents. Put delegated behavior in a skill or adjacent prompt resource and use each host's native generic subagents.

## Committing And Releasing

- Use Conventional Commits with a scope, following recent history.
- Keep `CHANGELOG.md` in Keep a Changelog format. Use `repo`, `skills`, `claude`, `codex`, `opencode`, or `pi` scopes as appropriate. Keep descriptions concise.
- Follow Semantic Versioning. Keep `plugin.json`, `.claude-plugin/plugin.json`, `.claude-plugin/marketplace.json`, `.codex-plugin/plugin.json`, `package.json`, the changelog release, and tag synchronized.

# AGENTS.md

Working guide for `vivshaw/skills`, viv shaw's personal agent skill suite. `vivshaw/skills` is a single package of software engineering, writing, and data visualization skills. It is portable across harnesses.

See [CONTRIBUTING.md](./docs/CONTRIBUTING.md) for specifics on the dev workflow.

## Developer tools

Use the included Nix shell for all developer tools.

## Adding skills

1. Check the existing skills for overlap before adding a new one.
2. Create `skills/<name>/SKILL.md` with Agent Skills-compatible `name` and `description` frontmatter.
3. Keep substantive behavior portable; isolate unavoidable host behavior in a thin adapter.
4. Use bare globally unique skill names in references.
5. Update the README contents and preserve upstream licenses.

Ensure your skill can work across all supported harnesses. Do not add custom agents. Put delegated behavior in a skill or adjacent prompt resource and use each host's native generic subagents. Do not add hooks, or reference harness-specific tools or internals.

Always reference other skills in backticks, as "the `bar` skill", or "`bar`".

Use the [standard frontmatter fields](https://agentskills.io/specification#frontmatter). The only extension is `disable-model-invocation`.

## Committing and releasing

- Use Conventional Commits with a scope, following recent history.
- Follow Semantic Versioning. Keep the version in `plugin.json`, `.claude-plugin/plugin.json`, `.claude-plugin/marketplace.json`, and `package.json` in sync with the release tag.
- If you merging in code from an external OSS skill, preserve its license and update the [README credits section](./README.md#credits).

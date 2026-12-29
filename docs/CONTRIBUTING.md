# Contribute to vivshaw/skills

## Set up the development environment

With [Nix](https://nixos.org/download) flakes enabled, run `nix develop` from the repository root. If you have [direnv](https://direnv.net/), it will automatically load the shell, and you can skip that step.

The shell provides Git, Node.js, npm, Bun, Python, uv, and pre-commit. Install the development dependencies and Git hooks once per checkout.

```sh
uv sync --all-groups
pre-commit install
```

## Edit a skill

Follow [the Agent Skills standard](https://agentskills.io/home). The root skill goes in `skills/<name>/SKILL.md`. Keep supporting files in the `references`, `assets`, and `scripts` directories based on their role. Use portable instructions such as "ask the user" instead of naming a particular host's tool.

If your skill needs tests, put them in `tools/<name>`.

After editing, update the [README contents section](../README.md#contents) if anything user-facing has changed.

The package tests accept all six [standard frontmatter fields](https://agentskills.io/specification#frontmatter). Support for the experimental `allowed-tools` field varies by host. Write skills so they work even when the host ignores it.

### Naming the skill

Skills should be named in gerund form, like `quuxing`, and in kebab case when they are multiword, like `fooing-a-bar`.

### Structuring skill markdown

Use standard Markdown headings, no more than 3 levels deep. Always use title case for headings. Whenever possible, make the skill a step-by-step runbook, with each L2 heading being a step.

- Use only a single L1 heading at the top of the skill, which should be the name of the skill. This can be followed by a brief blurb introducing the skill or explaining its core philosophy.
- Divide the rest of the skill into L2 headings. Each L2 heading should describe what its section does, plainly and concisely.
- Only if subsections are needed, use L3 headings for them.

Separate the L1 blurb and each L2 heading with horizontal rules: `---`. Don't separate L3 headings.

### Make a skill manual only

If a skill should run only at the user's request, set `disable-model-invocation: true` in its `SKILL.md` frontmatter. For Codex, add the following policy to `agents/openai.yaml` inside the skill directory.

```yaml
policy:
  allow_implicit_invocation: false
```

Then mark the skill **(manual only)** in the [README](../README.md#whats-inside).

### Update the `visualizing-data` style guide

The [visualization style guide](../skills/visualizing-data/assets/style-guide.html) demonstrates the colour palette, typography, and interactive charts in light and dark mode. Hover over a chart or focus it and use the arrow keys. Open its data table to check the values.

Edit [the generator](../tools/visualizing-data/build_style_guide.py) for chart data and CSS, [chart-layout.js](../tools/visualizing-data/chart-layout.js) for plot layout, or [style-guide.js](../tools/visualizing-data/style-guide.js) for interactions. Run `uv run python tools/visualizing-data/build_style_guide.py` to rebuild the HTML.

Only the style guide's browser tests need Chromium. Install Playwright's isolated copy with `uv run playwright install chromium`. If Chromium can't launch, pytest skips those tests but still checks that the HTML matches the generator. The `-rs` flag shows why tests were skipped.

## Test your changes

To see how an agent follows a skill, try that skill on a representative task.

Automatic precommit checks are configured, which are selected based on the files you stage. Editing `SKILL.md` alone will trigger only the package tests.

| What to check | Command |
|---|---|
| Skill frontmatter, package manifests, and the OpenCode adapter | `uv run pytest tools/test_package.py` |
| Chart colour accessibility in `visualizing-data` | `uv run pytest skills/visualizing-data/scripts` |
| Style guide for `visualizing-data` | `uv run pytest tools/visualizing-data -rs` |
| Full test suite | `uv run pytest -rs` |
| Python lint | `uv run ruff check skills/ tools/` |
| Python formatting | `uv run ruff format --check skills/ tools/` |
| Python types | `uv run mypy` |

## Supported hosts and packaging

`vivshaw/skills` supports 5 different harnesses: OpenCode, Pi, Codex, Claude Code, and any Agent Plugins compatible client. To maintain compatibility, avoid using any harness-specific features or terminology, such as hooks, custom agents, or directly referencing specific tools or internals.

Here's how the skills are packaged across harnesses. Make sure that all are updated in tandem when needed.

| Host | How it finds the skills |
|---|---|
| Agent Plugins clients | The repository root contains the [portable plugin manifest](../plugin.json). |
| Codex | Uses the Agent Plugins format plus a [Codex marketplace entry](../.agents/plugins/marketplace.json). |
| Claude Code | Uses a [marketplace entry](../.claude-plugin/marketplace.json) and [plugin manifest](../.claude-plugin/plugin.json). |
| OpenCode V2 | The npm package exports [opencode.js](../opencode.js), which registers each `SKILL.md` through `ctx.skill.transform`. |
| Pi | For both Git and npm installs, Pi reads `pi.skills` in [package.json](../package.json), which points to `./skills`. |

### Check the npm package

Run `npm pack --dry-run` to see which files OpenCode and Pi receive before shipping.

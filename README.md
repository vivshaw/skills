# vivshaw/skills

vivshaw/skills is a portable Agent Skills package for data visualization. The other skills are temporarily set aside for revision and consolidation.

## Install

vivshaw/skills ships the same `skills/` tree to Agent Plugins clients, Claude Code, Codex, OpenCode, and Pi. The package currently includes only `visualizing-data`. It contains no custom agents or lifecycle hooks.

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

Describe the visualization you need, or ask the host to use `visualizing-data`. The host discovers the skill from its description.

## Contents

- [visualizing-data](skills/visualizing-data/SKILL.md): data visualization with palette, typography, accessibility, and reference assets.

The skill and its supporting resources live under `skills/`.

## Development

See [docs/CONTRIBUTING.md](docs/CONTRIBUTING.md).

## Credits

vivshaw/skills is licensed under [CC BY-SA 4.0](LICENSE).

- Earlier skills adapted from `obra/superpowers` retains its [MIT license notice](LICENSE.superpowers).
- Earlier skills adapted from `ed3dai/ed3d-plugins` retains its [CC BY-SA 4.0 license notice](LICENSE.ed3d-plugins).
- The archived `simple-english` skill consolidates and adapts [AminBlg/SimpleEnglish](https://github.com/AminBlg/SimpleEnglish) and our former technical-prose skill under CC BY-SA 4.0. The upstream [MIT license notice](LICENSE.SimpleEnglish) and [ed3d-plugins attribution](LICENSE.ed3d-plugins) are preserved.
- The bundled Inter typeface is covered by its adjacent [SIL OFL 1.1 license](skills/visualizing-data/assets/fonts/OFL.txt).

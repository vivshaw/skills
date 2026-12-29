from __future__ import annotations

import json
import pathlib
import re
import subprocess

import pytest
import yaml

ROOT = pathlib.Path(__file__).resolve().parent.parent
SKILLS = ROOT / "skills"
SKILL_NAMES = sorted(p.name for p in SKILLS.iterdir() if p.is_dir())
STANDARD_FRONTMATTER = {
    "allowed-tools",
    "compatibility",
    "description",
    "license",
    "metadata",
    "name",
}
FRONTMATTER_EXTENSIONS = {"disable-model-invocation"}
AGENT_PLUGIN_SCHEMA = "https://agent-plugins.org/schemas/1.0.0/plugin.schema.json"
AGENT_PLUGIN_KEYS = {
    "$schema",
    "author",
    "description",
    "homepage",
    "keywords",
    "license",
    "name",
    "repository",
    "version",
}


def load_json(path: str) -> dict:
    return json.loads((ROOT / path).read_text())


def read_skill(path: pathlib.Path) -> tuple[dict, str]:
    text = path.read_bytes().decode("utf-8")
    match = re.match(r"---\r?\n(.*?)\r?\n---(?:\r?\n|$)", text, re.DOTALL)
    assert match, f"Missing YAML frontmatter in {path}"
    fields = yaml.safe_load(match[1])
    assert isinstance(fields, dict)
    return fields, text[match.end() :]


@pytest.mark.parametrize("name", SKILL_NAMES)
def test_skill_frontmatter(name: str) -> None:
    fields, _ = read_skill(SKILLS / name / "SKILL.md")
    assert fields.keys() <= STANDARD_FRONTMATTER | FRONTMATTER_EXTENSIONS
    assert fields.get("name") == name
    assert len(name) <= 64 and re.fullmatch(r"[a-z0-9]+(?:-[a-z0-9]+)*", name)
    description = fields.get("description")
    assert isinstance(description, str) and description.strip()
    assert len(description) <= 1024

    if "license" in fields:
        assert isinstance(fields["license"], str) and fields["license"].strip()
    if "compatibility" in fields:
        compatibility = fields["compatibility"]
        assert isinstance(compatibility, str) and compatibility.strip()
        assert len(compatibility) <= 500
    if "metadata" in fields:
        metadata = fields["metadata"]
        assert isinstance(metadata, dict)
        for key, value in metadata.items():
            assert isinstance(key, str) and isinstance(value, str)
    if "allowed-tools" in fields:
        tools = fields["allowed-tools"]
        assert isinstance(tools, str) and re.fullmatch(r"\S+(?: +\S+)*", tools)
    if "disable-model-invocation" in fields:
        assert isinstance(fields["disable-model-invocation"], bool)


@pytest.mark.parametrize("name", SKILL_NAMES)
def test_codex_invocation_policy(name: str) -> None:
    fields, _ = read_skill(SKILLS / name / "SKILL.md")
    config = SKILLS / name / "agents" / "openai.yaml"
    settings = yaml.safe_load(config.read_text()) if config.exists() else {}
    implicit = settings.get("policy", {}).get("allow_implicit_invocation", True)
    assert implicit is (not fields.get("disable-model-invocation", False)), config


@pytest.mark.parametrize("path", ["plugin.json", ".claude-plugin/plugin.json"])
def test_plugin_metadata_matches_package(path: str) -> None:
    package = load_json("package.json")
    plugin = load_json(path)

    assert package["name"] == "@vivshaw/skills"
    assert plugin["name"] == "skills"
    for field in ("version", "description", "author", "license"):
        assert plugin[field] == package[field], field
    assert plugin["homepage"] == package["homepage"].removesuffix("#readme")
    repository = package["repository"]["url"]
    assert plugin["repository"] == repository.removeprefix("git+").removesuffix(".git")


def test_marketplace_listings() -> None:
    package = load_json("package.json")
    claude = load_json(".claude-plugin/marketplace.json")
    codex = load_json(".agents/plugins/marketplace.json")

    for marketplace in (claude, codex):
        assert marketplace["name"] == "vivshaw"
        assert [plugin["name"] for plugin in marketplace["plugins"]] == ["skills"]

    assert codex["plugins"][0]["source"] == {"source": "local", "path": "./"}
    assert claude["owner"] == package["author"]
    assert claude["metadata"]["version"] == package["version"]
    listing = claude["plugins"][0]
    assert listing["version"] == package["version"]
    assert listing["description"] == package["description"]


def test_portable_plugin_manifest() -> None:
    plugin = load_json("plugin.json")

    assert plugin["$schema"] == AGENT_PLUGIN_SCHEMA
    assert plugin.keys() == AGENT_PLUGIN_KEYS
    assert plugin["repository"] == "https://github.com/vivshaw/skills"


def test_opencode_skill_registration() -> None:
    script = """
        import plugin from "@vivshaw/skills"
        const skills = new Map()
        const editor = {
            get: id => skills.get(id),
            add: skill => skills.set(skill.id, skill),
        }
        await plugin.setup({ skill: { transform: register => register(editor) } })
        console.log(JSON.stringify(Object.fromEntries(skills)))
    """
    command = ["bun", "--no-install", "--eval", script]
    registered = json.loads(subprocess.check_output(command, cwd=ROOT))
    paths = list(SKILLS.glob("*/SKILL.md"))
    assert set(registered) == {path.parent.name for path in paths}
    for path in paths:
        fields, body = read_skill(path)
        skill = registered[path.parent.name]
        assert skill["name"] == fields["name"]
        assert skill["description"] == fields["description"]
        assert skill.get("autoinvoke", True) == (not fields.get("disable-model-invocation"))
        assert pathlib.Path(skill["path"]) == path
        assert skill["content"] == body


def test_pi_package_registration() -> None:
    package = load_json("package.json")

    assert package["pi"]["skills"] == ["./skills"]
    assert "pi-package" in package["keywords"]

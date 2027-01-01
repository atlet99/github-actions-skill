"""Check the plugin manifests and the skill against the Agent Skills specification."""

import json
import re
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parent.parent
SKILL_DIR = ROOT / "skills/github-actions"
MANIFESTS = (".claude-plugin/plugin.json", "plugin.json", "gemini-extension.json")
MARKETPLACES = (".claude-plugin/marketplace.json", ".agents/plugins/marketplace.json")


def check_manifests():
    loaded = [json.loads((ROOT / path).read_text(encoding="utf-8")) for path in MANIFESTS]
    for key in ("name", "version", "description"):
        values = {manifest[key] for manifest in loaded}
        assert len(values) == 1, f"{key} differs between manifests: {values}"

    for path in MARKETPLACES:
        market = json.loads((ROOT / path).read_text(encoding="utf-8"))
        assert market["name"] == "atlet99", f"{path}: README.md installs from marketplace atlet99"
        assert [p["name"] for p in market["plugins"]] == [loaded[0]["name"]], f"{path}: entry name"

    version = loaded[0]["version"]
    assert re.fullmatch(r"\d+\.\d+\.\d+", version), "version must be X.Y.Z"
    readme = (ROOT / "README.md").read_text(encoding="utf-8")
    tags = set(re.findall(r"\bv\d+\.\d+\.\d+\b", readme))
    assert tags == {f"v{version}"}, f"README.md must use tag v{version}, found {tags}"
    return version


def check_skill(version):
    text = (SKILL_DIR / "SKILL.md").read_text(encoding="utf-8")
    match = re.match(r"---\n(.*?)\n---\n", text, re.S)
    assert match, "SKILL.md has no frontmatter"
    fields = yaml.safe_load(match[1])

    name = fields["name"]
    assert re.fullmatch(r"[a-z0-9]+(-[a-z0-9]+)*", name) and len(name) <= 64, "invalid skill name"
    assert name == SKILL_DIR.name, "skill name must match its directory"
    assert 1 <= len(fields["description"]) <= 1024, "description must be 1-1024 characters"
    assert 1 <= len(fields["compatibility"]) <= 500, "compatibility must be 1-500 characters"
    assert all(isinstance(v, str) for v in fields["metadata"].values()), "metadata must be strings"
    assert fields["metadata"]["version"] == version, "SKILL.md version differs from the manifests"
    assert len(text.splitlines()) < 500, "SKILL.md must stay under 500 lines"

    for path in re.findall(r"`((?:references|scripts)/[\w.-]+)`", text):
        assert (SKILL_DIR / path).is_file(), f"SKILL.md refers to missing {path}"
    for path in (SKILL_DIR / "assets/templates").iterdir():
        assert f"`{path.name}`" in text, f"SKILL.md does not mention template {path.name}"
        yaml.safe_load(path.read_text(encoding="utf-8"))


if __name__ == "__main__":
    check_skill(check_manifests())
    print("ok")

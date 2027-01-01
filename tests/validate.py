"""Check the plugin manifests and the skill against the Agent Skills specification."""
import json
import re
import unicodedata
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SKILL_DIR = ROOT / "skills/github-actions"
MANIFESTS = (".claude-plugin/plugin.json", "plugin.json", "gemini-extension.json")


def check_manifests():
    loaded = [json.loads((ROOT / path).read_text(encoding="utf-8")) for path in MANIFESTS]
    for key in ("name", "version", "description"):
        values = {manifest[key] for manifest in loaded}
        assert len(values) == 1, f"{key} differs between manifests: {values}"

    market = json.loads((ROOT / ".claude-plugin/marketplace.json").read_text(encoding="utf-8"))
    assert [p["name"] for p in market["plugins"]] == [loaded[0]["name"]], "marketplace entry name"
    return loaded[0]["version"]


def check_skill(version):
    text = (SKILL_DIR / "SKILL.md").read_text(encoding="utf-8")
    match = re.match(r"---\n(.*?)\n---\n", text, re.S)
    assert match, "SKILL.md has no frontmatter"
    # shortcut: reads one-line `key: value` pairs only, use a YAML parser if values go multiline
    fields = {
        key: value.strip().strip('"')
        for key, value in re.findall(r"^ *([a-z-]+):(.*)$", match[1], re.M)
    }
    name = fields["name"]
    assert re.fullmatch(r"[a-z0-9]+(-[a-z0-9]+)*", name) and len(name) <= 64, "invalid skill name"
    assert name == SKILL_DIR.name, "skill name must match its directory"
    assert 1 <= len(fields["description"]) <= 1024, "description must be 1-1024 characters"
    assert 1 <= len(fields["compatibility"]) <= 500, "compatibility must be 1-500 characters"
    assert fields["version"] == version, "SKILL.md version differs from the manifests"
    assert len(text.splitlines()) < 500, "SKILL.md must stay under 500 lines"

    for path in re.findall(r"`((?:references|scripts)/[\w.-]+)`", text):
        assert (SKILL_DIR / path).is_file(), f"SKILL.md refers to missing {path}"


def check_hidden_characters():
    """Invisible characters can hide instructions from a human reviewer."""
    for path in SKILL_DIR.rglob("*"):
        if path.is_file() and "__pycache__" not in path.parts:
            for number, line in enumerate(path.read_text(encoding="utf-8").split("\n"), 1):
                hidden = [f"U+{ord(c):04X}" for c in line if unicodedata.category(c) in ("Cf", "Co")]
                assert not hidden, f"{path.relative_to(ROOT)}:{number}: hidden characters {hidden}"


if __name__ == "__main__":
    check_skill(check_manifests())
    check_hidden_characters()
    print("ok")

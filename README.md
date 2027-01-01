# GitHub Actions Skill

[![Validate](https://github.com/atlet99/github-actions-skill/actions/workflows/validate.yml/badge.svg)](https://github.com/atlet99/github-actions-skill/actions/workflows/validate.yml)
[![License: MIT](https://img.shields.io/badge/license-MIT-blue.svg)](LICENSE)
[![Agent Skills](https://img.shields.io/badge/Agent_Skills-specification-informational.svg)](https://agentskills.io/specification)

An [Agent Skill](https://agentskills.io) that helps coding agents write, review, secure and update GitHub Actions workflows and custom actions.

## Features

- **Security:** least-privilege `permissions`, script injection, `pull_request_target`, OIDC, cache poisoning
- **Dependencies:** SHA pinning, `actions.lock`, Dependabot, major version upgrades
- **Releases:** SemVer, tags and releases for your own actions and reusable workflows
- **Platform changes of 2026:** new syntax, runner labels, removed features
- **Live versions:** a script resolves action tags to commit SHAs, so the agent does not guess them
- **Templates:** CI, OIDC deploy, reusable workflow, composite action, action release, Dependabot

## Install

### As a plugin

Claude Code:

```bash
claude plugin marketplace add atlet99/github-actions-skill
claude plugin install github-actions-skill@github-actions-skill
```

| Agent | How to install |
| :--- | :--- |
| Codex | `codex plugin marketplace add atlet99/github-actions-skill`, then install the plugin from that marketplace in the app |
| GitHub Copilot CLI | `copilot plugin marketplace add atlet99/github-actions-skill`, then `copilot plugin install github-actions-skill@github-actions-skill` |
| VS Code | Run **Chat: Manage Plugin Marketplaces** from the Command Palette, add `atlet99/github-actions-skill`, then install the plugin |
| Gemini CLI | `gemini extensions install https://github.com/atlet99/github-actions-skill --ref v1.0.0` |

### As a skill, for any other agent

With [GitHub CLI](https://cli.github.com/manual/gh_skill_install), which installs the latest release:

```bash
gh skill install atlet99/github-actions-skill github-actions --agent cursor
```

Replace `cursor` with your agent, for example `antigravity-cli`, `opencode`, `kiro-cli` or `roo`. Add `--scope user` to install for all projects.

Without GitHub CLI, use `npx skills add atlet99/github-actions-skill@v1.0.0`, or unpack `github-actions.skill` (a ZIP archive) from the [latest release](https://github.com/atlet99/github-actions-skill/releases/latest) into the directory your agent scans, usually `.agents/skills/`.

## Usage

Ask for what you need, for example:

```text
Review .github/workflows for security problems
Add a CI workflow for this project
Update all actions to their latest versions and pin them by SHA
```

## Versions

Marketplaces install the latest released tag, not the `main` branch. In every release, the tag, the manifests and both marketplace catalogs carry the same version, so a catalog added at a tag always installs that version.

To stay on one version, or to roll back, choose it on the [releases page](https://github.com/atlet99/github-actions-skill/releases), put its tag instead of `v1.0.0` and run:

```bash
# Claude Code
claude plugin marketplace remove github-actions-skill
claude plugin marketplace add atlet99/github-actions-skill@v1.0.0
claude plugin install github-actions-skill@github-actions-skill

# Codex, then install the plugin again in the app
codex plugin marketplace remove github-actions-skill
codex plugin marketplace add atlet99/github-actions-skill --ref v1.0.0

# GitHub Copilot CLI
copilot plugin marketplace remove github-actions-skill --force
copilot plugin marketplace add atlet99/github-actions-skill#v1.0.0
copilot plugin install github-actions-skill@github-actions-skill

# Gemini CLI
gemini extensions uninstall github-actions-skill
gemini extensions install https://github.com/atlet99/github-actions-skill --ref v1.0.0

# Any other agent, with GitHub CLI
gh skill install atlet99/github-actions-skill github-actions --agent cursor --pin v1.0.0 --force
```

On a first install, skip the `remove` and `uninstall` lines: they delete the installed plugin. To return to the latest version, repeat the commands without the tag.

Version 1.0.0 named its marketplace `atlet99`: when rolling back to it, install `github-actions-skill@atlet99`.

To update:

| Agent | Command |
| :--- | :--- |
| Claude Code | `claude plugin update github-actions-skill@github-actions-skill` |
| Codex | `codex plugin marketplace upgrade github-actions-skill` |
| GitHub Copilot CLI | `copilot plugin update github-actions-skill` |
| Any other, with GitHub CLI | `gh skill update github-actions` |

Releases are immutable and signed by GitHub Actions, without long-lived keys. To verify one:

```bash
gh release verify v1.0.0 --repo atlet99/github-actions-skill
gh release download v1.0.0 --repo atlet99/github-actions-skill --pattern github-actions.skill
gh attestation verify github-actions.skill --repo atlet99/github-actions-skill \
  --signer-workflow atlet99/github-actions-skill/.github/workflows/release.yml
```

## Requirements

| Tool | Needed for |
| :--- | :--- |
| `git`, `python3`, network access to `github.com` | Resolving action versions |
| `bash` | Running the checks |
| [`actionlint`](https://github.com/rhysd/actionlint), [`zizmor`](https://github.com/zizmorcore/zizmor), [`gh`](https://cli.github.com) | Optional: syntax, security and lockfile checks. Missing tools are skipped |

## What's inside

Everything is in [`skills/github-actions`](skills/github-actions):

| Path | Contents |
| :--- | :--- |
| [`SKILL.md`](skills/github-actions/SKILL.md) | Workflow and mandatory rules, loaded when the skill activates |
| [`references/`](skills/github-actions/references) | Security, style, updating, versioning and platform details, read on demand |
| [`scripts/resolve_action.py`](skills/github-actions/scripts/resolve_action.py) | Prints the latest stable tag and commit SHA of an action |
| [`scripts/check.sh`](skills/github-actions/scripts/check.sh) | Runs the installed linters without changing files |
| [`assets/templates/`](skills/github-actions/assets/templates) | Starting points for workflows and actions |

## Security

> [!IMPORTANT]
> A skill runs with your agent's permissions. Read it before installing, and pin it to a version you have reviewed.

[SECURITY.md](SECURITY.md) lists what the scripts run, which hosts they contact and how to report a vulnerability.

## Development

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install --require-hashes --only-binary :all: -r requirements.txt

python tests/security_check.py        # skill security
python tests/validate.py              # specification and manifests
python -m unittest discover -s tests  # tests of the security check
ruff check . && ruff format --check .
shellcheck skills/github-actions/scripts/*.sh
zizmor .github
```

CI runs the same commands. `claude plugin validate . --strict` is worth running before a release.

### Releasing

Merging a change to `skills/github-actions/` into `main` publishes a release; other changes do not. The [Release workflow](.github/workflows/release.yml) then:

1. picks the version from the commits that touched the skill: `[FEATURE]` or `[ADD]` raises the minor version, anything else the patch version;
2. writes it to `SKILL.md`, the manifests, both marketplaces and this README, and runs the checks;
3. signs the package, commits the new version with `CHANGELOG.md`, creates the tag and publishes the release.

Do not raise the version in a pull request, except for a major version: set that one by hand in all of these files. A published version cannot be changed: fix mistakes in the next one.

[git-cliff](https://git-cliff.org) builds the changelog and the release notes from commit messages, grouped by their `[TYPE]` ([`cliff.toml`](cliff.toml)). To preview the next release:

```bash
git-cliff --unreleased
```

## Author

Abdurakhman Rakhmankulov ([@atlet99](https://github.com/atlet99))

## License

[MIT](LICENSE) © Abdurakhman Rakhmankulov

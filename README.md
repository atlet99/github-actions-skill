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

## Quick start

In Claude Code:

```bash
claude plugin marketplace add atlet99/github-actions-skill
claude plugin install github-actions-skill@atlet99
```

Then ask for what you need, for example:

```text
Review .github/workflows for security problems
Add a CI workflow for this project
Update all actions to their latest versions and pin them by SHA
```

<details>
<summary>Codex</summary>

```bash
codex plugin marketplace add atlet99/github-actions-skill
```

Then install the plugin from the added marketplace.

</details>

<details>
<summary>GitHub Copilot CLI</summary>

```bash
copilot plugin install atlet99/github-actions-skill
```

</details>

<details>
<summary>Gemini CLI</summary>

```bash
gemini extensions install https://github.com/atlet99/github-actions-skill
```

</details>

<details>
<summary>Cursor and other agents</summary>

```bash
npx skills add atlet99/github-actions-skill
```

Or copy `skills/github-actions` into the directory your agent scans, for example `.agents/skills/`.

</details>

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
> A skill runs with your agent's permissions. Read it before installing, and pin it to a commit you have reviewed.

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

When releasing, set the same `version` in `SKILL.md`, `.claude-plugin/plugin.json`, `plugin.json` and `gemini-extension.json`; the check fails if they differ. Claude Code users only receive an update when the version changes.

## Author

Abdurakhman Rakhmankulov ([@atlet99](https://github.com/atlet99))

## License

[MIT](LICENSE) © Abdurakhman Rakhmankulov

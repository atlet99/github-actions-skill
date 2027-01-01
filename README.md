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
- **Safe versions:** a script finds the commit SHA of an action, skips versions with known vulnerabilities and verifies existing pins
- **Templates:** CI, OIDC deploy, reusable workflow, composite action, action release, Dependabot

## Install

Pick your agent, copy the block and paste it into a terminal:

[Claude Code](#claude-code) · [Codex](#codex) · [GitHub Copilot CLI](#github-copilot-cli) · [VS Code](#vs-code) · [Gemini CLI](#gemini-cli) · [Cursor, OpenCode, Antigravity and others](#cursor-opencode-antigravity-and-others)

You get the latest [release](https://github.com/atlet99/github-actions-skill/releases), not the `main` branch.

### Claude Code

```bash
claude plugin marketplace add atlet99/github-actions-skill
claude plugin install github-actions-skill@github-actions-skill
```

<details>
<summary>Update, pin a version or roll back</summary>

Update, then start a new session or run `/reload-plugins`:

```bash
claude plugin marketplace update github-actions-skill
claude plugin update github-actions-skill@github-actions-skill
```

Switch to a specific version:

```bash
claude plugin marketplace remove github-actions-skill
claude plugin marketplace add atlet99/github-actions-skill@v1.1.3
claude plugin install github-actions-skill@github-actions-skill
```

</details>

### Codex

```bash
codex plugin marketplace add atlet99/github-actions-skill
```

Then open the plugin list in the app and install **GitHub Actions Skill**.

<details>
<summary>Update, pin a version or roll back</summary>

Update:

```bash
codex plugin marketplace upgrade github-actions-skill
```

Switch to a specific version, then install the plugin again in the app:

```bash
codex plugin marketplace remove github-actions-skill
codex plugin marketplace add atlet99/github-actions-skill --ref v1.1.3
```

</details>

### GitHub Copilot CLI

```bash
copilot plugin marketplace add atlet99/github-actions-skill
copilot plugin install github-actions-skill@github-actions-skill
```

<details>
<summary>Update, pin a version or roll back</summary>

Update:

```bash
copilot plugin marketplace update github-actions-skill
copilot plugin update github-actions-skill
```

Switch to a specific version:

```bash
copilot plugin marketplace remove github-actions-skill --force
copilot plugin marketplace add atlet99/github-actions-skill#v1.1.3
copilot plugin install github-actions-skill@github-actions-skill
```

</details>

### VS Code

1. Open the Command Palette and run **Chat: Manage Plugin Marketplaces**.
2. Choose **Add Marketplace...** and paste:

   ```text
   atlet99/github-actions-skill
   ```

3. Find **GitHub Actions Skill** in the plugin list and install it.

### Gemini CLI

```bash
gemini extensions install https://github.com/atlet99/github-actions-skill --ref v1.1.3
```

<details>
<summary>Switch to another version</summary>

Run this, then restart Gemini CLI:

```bash
gemini extensions uninstall github-actions-skill
gemini extensions install https://github.com/atlet99/github-actions-skill --ref v1.1.3
```

</details>

### Cursor, OpenCode, Antigravity and others

Run this in your project. It needs [GitHub CLI](https://cli.github.com) and installs into `.agents/skills/`, which Cursor, OpenCode, Antigravity, Cline and Amp share:

```bash
gh skill install atlet99/github-actions-skill github-actions --agent universal
```

Kiro:

```bash
gh skill install atlet99/github-actions-skill github-actions --agent kiro-cli
```

Roo Code:

```bash
gh skill install atlet99/github-actions-skill github-actions --agent roo
```

For any other agent, take its name from `gh skill install --help`. Add `--scope user` to install for all your projects.

<details>
<summary>Update, pin a version or roll back</summary>

Update, including a pinned version (confirm when asked):

```bash
gh skill update github-actions --unpin
```

Switch to a specific version (replace `universal` with your agent if you used another one):

```bash
gh skill install atlet99/github-actions-skill github-actions --agent universal --pin v1.1.3 --force
```

</details>

<details>
<summary>Without GitHub CLI</summary>

With Node.js:

```bash
npx skills add atlet99/github-actions-skill@v1.1.3
```

Or download `github-actions.skill` from the [latest release](https://github.com/atlet99/github-actions-skill/releases/latest) and unpack it (it is a ZIP archive) into `.agents/skills/`.

</details>

### About versions

- To roll back, replace `v1.1.3` in the command with any tag from the [releases page](https://github.com/atlet99/github-actions-skill/releases). A marketplace added at a tag always installs that version.
- `marketplace remove` also deletes the installed plugin. If the marketplace was not added before, ignore its error.
- To return to the latest version, remove the marketplace and repeat the install commands.
- Version 1.0.0 named its marketplace `atlet99`, so its plugin is `github-actions-skill@atlet99`.

## Usage

Ask your agent in plain words. The skill activates by itself:

```text
Review .github/workflows for security problems
```

```text
Add a CI workflow for this project
```

```text
Update all actions to their latest versions and pin them by SHA
```

## Verify a release

Releases are immutable and signed by GitHub Actions, without long-lived keys.

```bash
gh release verify v1.1.3 --repo atlet99/github-actions-skill
```

<details>
<summary>Verify the downloaded package</summary>

```bash
gh release download v1.1.3 --repo atlet99/github-actions-skill --pattern github-actions.skill
gh attestation verify github-actions.skill --repo atlet99/github-actions-skill --signer-workflow atlet99/github-actions-skill/.github/workflows/release.yml
```

</details>

## Requirements

| Tool | Needed for |
| :--- | :--- |
| `git`, `python3`, network access to `github.com` and `api.github.com` | Resolving and verifying action versions |
| `bash` | Running the checks |
| [`actionlint`](https://github.com/rhysd/actionlint), [`zizmor`](https://github.com/zizmorcore/zizmor), [`gh`](https://cli.github.com) | Optional: syntax, security and lockfile checks. Missing tools are skipped |

## What's inside

Everything is in [`skills/github-actions`](skills/github-actions):

| Path | Contents |
| :--- | :--- |
| [`SKILL.md`](skills/github-actions/SKILL.md) | Workflow and mandatory rules, loaded when the skill activates |
| [`references/`](skills/github-actions/references) | Security, style, updating, versioning and platform details, read on demand |
| [`scripts/resolve_action.py`](skills/github-actions/scripts/resolve_action.py) | Prints a safe version of an action with its commit SHA, and verifies existing pins |
| [`scripts/check.sh`](skills/github-actions/scripts/check.sh) | Verifies pins and runs the installed linters, without changing files |
| [`assets/templates/`](skills/github-actions/assets/templates) | Starting points for workflows and actions |

## Security

> [!IMPORTANT]
> A skill runs with your agent's permissions. Read it before installing, and pin it to a version you have reviewed.

[SECURITY.md](SECURITY.md) lists what the scripts run, which hosts they contact and how to report a vulnerability.

## Development

Set up once:

```bash
python3 -m venv .venv
.venv/bin/python -m pip install --require-hashes --only-binary :all: -r requirements.txt
```

Run the same checks as CI:

```bash
source .venv/bin/activate
python tests/security_check.py
python tests/validate.py
python -m unittest discover -s tests
python skills/github-actions/scripts/resolve_action.py --verify .github skills
ruff check .
ruff format --check .
shellcheck skills/github-actions/scripts/*.sh
zizmor .github
```

`claude plugin validate . --strict` is worth running before a release.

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

# GitHub Actions Skill

[![Validate](https://github.com/atlet99/github-actions-skill/actions/workflows/validate.yml/badge.svg)](https://github.com/atlet99/github-actions-skill/actions/workflows/validate.yml)
[![Release](https://img.shields.io/github/v/release/atlet99/github-actions-skill)](https://github.com/atlet99/github-actions-skill/releases/latest)
[![Agent Skills](https://img.shields.io/badge/Agent_Skills-specification-informational.svg)](https://agentskills.io/specification)
[![License: MIT](https://img.shields.io/badge/license-MIT-blue.svg)](LICENSE)

An [Agent Skill](https://agentskills.io) that teaches coding agents to write, review, secure and update GitHub Actions.

GitHub Actions changed a lot in 2026, so what a model remembers may be outdated or unsafe. With this skill your agent looks up action versions live, pins them by commit SHA and follows current security rules.

[Install](#install) · [Use](#use) · [What it covers](#what-it-covers) · [Versions](#about-versions) · [Security](#security) · [Contribute](#contributing)

## Install

Open your agent and copy the commands.

<details open>
<summary><b>Claude Code</b></summary>

```bash
claude plugin marketplace add atlet99/github-actions-skill
claude plugin install github-actions-skill@github-actions-skill
```

Update, then start a new session or run `/reload-plugins`:

```bash
claude plugin marketplace update github-actions-skill
claude plugin update github-actions-skill@github-actions-skill
```

Switch to a specific version:

```bash
claude plugin marketplace remove github-actions-skill
claude plugin marketplace add atlet99/github-actions-skill@v1.2.0
claude plugin install github-actions-skill@github-actions-skill
```

</details>

<details>
<summary><b>Cursor, Antigravity, Cline, Amp</b></summary>

Run this in your project. It needs [GitHub CLI](https://cli.github.com) and installs into `.agents/skills/`, which these agents share:

```bash
gh skill install atlet99/github-actions-skill github-actions --agent universal
```

Update, including a pinned version (confirm when asked):

```bash
gh skill update github-actions --unpin
```

Switch to a specific version:

```bash
gh skill install atlet99/github-actions-skill github-actions --agent universal --pin v1.2.0 --force
```

</details>

<details>
<summary><b>OpenCode</b></summary>

OpenCode 2 installs the skill as a plugin and keeps it on the latest release:

```bash
opencode plugin add 'github:atlet99/github-actions-skill#semver:*'
```

Update now instead of waiting for the daily check:

```bash
opencode plugin update 'github:atlet99/github-actions-skill#semver:*'
```

Switch to a specific version:

```bash
opencode plugin remove 'github:atlet99/github-actions-skill#semver:*'
opencode plugin add 'github:atlet99/github-actions-skill#v1.2.0'
```

OpenCode 1 has no such command. Use [GitHub CLI](https://cli.github.com) in your project:

```bash
gh skill install atlet99/github-actions-skill github-actions --agent opencode
```

</details>

<details>
<summary><b>Codex</b></summary>

```bash
codex plugin marketplace add atlet99/github-actions-skill
codex plugin add github-actions-skill@github-actions-skill
```

In the app, you can install **GitHub Actions Skill** from the plugin list instead of the second command.

Update:

```bash
codex plugin marketplace upgrade github-actions-skill
```

Switch to a specific version:

```bash
codex plugin marketplace remove github-actions-skill
codex plugin marketplace add atlet99/github-actions-skill --ref v1.2.0
codex plugin add github-actions-skill@github-actions-skill
```

</details>

<details>
<summary><b>GitHub Copilot CLI</b></summary>

```bash
copilot plugin marketplace add atlet99/github-actions-skill
copilot plugin install github-actions-skill@github-actions-skill
```

Update:

```bash
copilot plugin marketplace update github-actions-skill
copilot plugin update github-actions-skill
```

Switch to a specific version:

```bash
copilot plugin marketplace remove github-actions-skill --force
copilot plugin marketplace add atlet99/github-actions-skill#v1.2.0
copilot plugin install github-actions-skill@github-actions-skill
```

</details>

<details>
<summary><b>VS Code</b></summary>

1. Open the Command Palette and run **Chat: Manage Plugin Marketplaces**.
2. Choose **Add Marketplace...** and paste:

   ```text
   atlet99/github-actions-skill
   ```

3. Find **GitHub Actions Skill** in the plugin list and install it.

</details>

<details>
<summary><b>Gemini CLI</b></summary>

```bash
gemini extensions install https://github.com/atlet99/github-actions-skill --ref v1.2.0
```

Update or switch to another version, then restart Gemini CLI:

```bash
gemini extensions uninstall github-actions-skill
gemini extensions install https://github.com/atlet99/github-actions-skill --ref v1.2.0
```

</details>

<details>
<summary><b>Pi</b></summary>

```bash
pi install git:github.com/atlet99/github-actions-skill
```

Update:

```bash
pi update git:github.com/atlet99/github-actions-skill
```

Switch to a specific version:

```bash
pi install git:github.com/atlet99/github-actions-skill@v1.2.0
```

</details>

<details>
<summary><b>Kiro, Roo Code and other agents</b></summary>

These commands need [GitHub CLI](https://cli.github.com).

Kiro:

```bash
gh skill install atlet99/github-actions-skill github-actions --agent kiro-cli
```

Roo Code:

```bash
gh skill install atlet99/github-actions-skill github-actions --agent roo
```

For any other agent, such as Grok, Devin, Goose or Qwen Code, take its name from `gh skill install --help`. Add `--scope user` to install for all your projects.

</details>

<details>
<summary><b>Without GitHub CLI</b></summary>

With Node.js:

```bash
npx skills add atlet99/github-actions-skill@v1.2.0
```

Or download `github-actions.skill` from the [latest release](https://github.com/atlet99/github-actions-skill/releases/latest) and unpack it (it is a ZIP archive) into `.agents/skills/`.

</details>

## Use

Ask in plain words. The skill activates by itself:

```text
Review .github/workflows for security problems
```

```text
Update all actions to their latest versions and pin them by SHA
```

```text
Add a CI workflow for this project
```

The agent edits the files, runs the available checks and reports what it could not check. The skill tells it to ask you before pushing tags, publishing or widening permissions.

## What it covers

| Topic | What your agent gets |
| :--- | :--- |
| [Security](skills/github-actions/references/security.md) | Least-privilege `permissions`, script injection, `pull_request_target`, OIDC, cache poisoning |
| [Dependencies](skills/github-actions/references/updating.md) | SHA pinning, `actions.lock`, Dependabot, major upgrades |
| [Style](skills/github-actions/references/style.md) | Naming, structure, readable logs and the new 2026 syntax |
| [Reuse](skills/github-actions/references/reuse.md) | Composite and nested actions, reusable workflows, how to reference them |
| [Releases](skills/github-actions/references/versioning.md) | SemVer, tags and releases of your own actions |
| [Platform changes](skills/github-actions/references/platform-2026.md) | What changed in 2026, runner labels, removed features |
| [Templates](skills/github-actions/assets/templates) | CI, OIDC deploy, reusable workflow, composite action, action release, Dependabot |
| [Scripts](skills/github-actions/scripts) | `resolve_action.py` finds a safe version and its SHA, `check.sh` runs the linters |

The scripts need `git`, `python3`, `bash` and access to `github.com` and `api.github.com`. [`actionlint`](https://github.com/rhysd/actionlint), [`zizmor`](https://github.com/zizmorcore/zizmor) and [`gh`](https://cli.github.com) are optional: without them some checks are skipped.

## About versions

- You get the latest [release](https://github.com/atlet99/github-actions-skill/releases), not the `main` branch. The exception is Pi, which follows `main` unless you add a tag. What changed is in the [changelog](CHANGELOG.md).
- To roll back, replace `v1.2.0` in the command for your agent with any released tag.
- A marketplace added at a tag always installs that version. To return to the latest one, remove the marketplace and repeat the install commands.
- `marketplace remove` also deletes the installed plugin. If the marketplace was not added before, ignore its error.
- Version 1.0.0 named its marketplace `atlet99`, so its plugin is `github-actions-skill@atlet99`.

## Security

> [!IMPORTANT]
> A skill runs with your agent's permissions. Read it before installing, and pin it to a version you have reviewed.

Releases are immutable and signed by GitHub Actions, without long-lived keys. Check one before installing:

```bash
gh release verify v1.2.0 --repo atlet99/github-actions-skill
```

<details>
<summary>Verify the downloaded package</summary>

```bash
gh release download v1.2.0 --repo atlet99/github-actions-skill --pattern github-actions.skill
gh attestation verify github-actions.skill --repo atlet99/github-actions-skill --signer-workflow atlet99/github-actions-skill/.github/workflows/release.yml
```

</details>

[SECURITY.md](SECURITY.md) lists what the scripts run, which hosts they contact, what CI checks and how to report a vulnerability.

## Contributing

Found outdated advice? [Open an issue](https://github.com/atlet99/github-actions-skill/issues/new/choose) with a link to the source. To change something yourself, read [CONTRIBUTING.md](CONTRIBUTING.md).

## License

[MIT](LICENSE) © Abdurakhman Rakhmankulov ([@atlet99](https://github.com/atlet99))

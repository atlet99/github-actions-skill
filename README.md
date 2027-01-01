# GitHub Actions Skill

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="docs/images/banner-dark.svg">
  <img src="docs/images/banner-light.svg" width="880" alt="Changes the skill makes: version tags become pinned commits, untrusted input goes through variables, permissions become minimal">
</picture>

[![Validate](https://github.com/atlet99/github-actions-skill/actions/workflows/validate.yml/badge.svg)](https://github.com/atlet99/github-actions-skill/actions/workflows/validate.yml)
[![Release](https://img.shields.io/github/v/release/atlet99/github-actions-skill)](https://github.com/atlet99/github-actions-skill/releases/latest)
[![Agent Skills](https://img.shields.io/badge/Agent_Skills-specification-informational.svg)](https://agentskills.io/specification)
[![License: MIT](https://img.shields.io/badge/license-MIT-blue.svg)](LICENSE)

An [Agent Skill](https://agentskills.io) that teaches coding agents to write, review, secure and update GitHub Actions.

GitHub Actions changed a lot in 2026, so what a model remembers may be outdated or unsafe. With this skill your agent looks up action versions live, pins them by commit SHA and follows current security rules.

[Ask](#what-can-i-ask-for) · [Example](#before-and-after) · [Install](#install) · [First check](#run-a-first-check) · [What it covers](#what-it-covers) · [Security](#security) · [Contribute](#contributing)

## What can I ask for?

Ask in plain words. The skill activates by itself.

| You have | Ask your agent | You get |
| :--- | :--- | :--- |
| Workflows nobody has reviewed | “Review .github/workflows for security problems” | Problems ranked by risk, with fixes |
| Actions on old tags | “Update all actions to their latest versions and pin them by SHA” | Commits looked up live, checked for known vulnerabilities |
| A project without CI | “Add a CI workflow for this project” | A workflow for your stack with minimal permissions and timeouts |
| The same steps in several workflows | “Move the repeated steps into a composite action” | One action in your repository, called without a checkout |
| A failed run | “Find out why the last run failed” | The cause and a fix |

The agent edits the files, runs the available checks and reports what it could not check. The skill tells it to ask you before pushing tags, publishing or widening permissions.

## Before and after

One request to Claude Sonnet with the skill: “Review .github/workflows for security problems and fix them”. An excerpt of the result:

```diff
-  pull_request_target:
+  pull_request:
+
+permissions: {}

-      - uses: actions/checkout@v4
-        with:
-          ref: ${{ github.event.pull_request.head.sha }}
+      - uses: actions/checkout@3d3c42e5aac5ba805825da76410c181273ba90b1 # v7.0.1
+        with:
+          persist-credentials: false

-      - run: echo "Tested ${{ github.event.pull_request.title }}" >> $GITHUB_STEP_SUMMARY
+      - name: Summary
+        env:
+          PR_TITLE: ${{ github.event.pull_request.title }}
+        run: echo "Tested ${PR_TITLE:-$GITHUB_SHA}" >> "$GITHUB_STEP_SUMMARY"
```

Before, anyone could open a pull request and run its code with the repository's token. [`zizmor`](https://github.com/zizmorcore/zizmor) reported 12 problems before and none after. See [both files and how this was made](docs/example/README.md).

## Install

Claude Code:

```bash
claude plugin marketplace add atlet99/github-actions-skill
claude plugin install github-actions-skill@github-actions-skill
```

Codex:

```bash
codex plugin marketplace add atlet99/github-actions-skill
codex plugin add github-actions-skill@github-actions-skill
```

OpenCode 2:

```bash
opencode plugin add 'github:atlet99/github-actions-skill#semver:*'
```

Cursor, Antigravity, Cline and Amp, with [GitHub CLI](https://cli.github.com) in your project:

```bash
gh skill install atlet99/github-actions-skill github-actions --agent universal
```

**[All agents, updates and rollback](docs/install.md)**: also GitHub Copilot CLI, VS Code, Gemini CLI, Pi, Kiro, Roo Code and installation without GitHub CLI.

You get the latest [release](https://github.com/atlet99/github-actions-skill/releases). What changed is in the [changelog](CHANGELOG.md).

## Run a first check

The agent runs this script by itself, but you can also start it by hand. In a project where the skill is in `.agents/skills/`:

```bash
bash .agents/skills/github-actions/scripts/check.sh
```

It verifies pinned commits, then runs `actionlint`, `zizmor` and the lockfile check if they are installed. It changes no files.

| Exit code | Meaning |
| :--- | :--- |
| 0 | No problems found |
| 1 | Problems found, see the output |
| 2 | Nothing was checked: no workflows here, or no linter is installed |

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

## Star history

<a href="https://star-history.com/#atlet99/github-actions-skill&Date">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="https://api.star-history.com/svg?repos=atlet99/github-actions-skill&type=Date&theme=dark">
    <img src="https://api.star-history.com/svg?repos=atlet99/github-actions-skill&type=Date" width="600" alt="Chart of GitHub stars over time">
  </picture>
</a>

## License

[MIT](LICENSE) © Abdurakhman Rakhmankulov ([@atlet99](https://github.com/atlet99))

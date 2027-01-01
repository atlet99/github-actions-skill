# Install, update, roll back

Find your agent and copy the commands. Start a new session afterwards.

## Claude Code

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

## Cursor, Antigravity, Cline, Amp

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

## OpenCode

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

## Codex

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

## GitHub Copilot CLI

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

## VS Code

1. Open the Command Palette and run **Chat: Manage Plugin Marketplaces**.
2. Choose **Add Marketplace...** and paste:

   ```text
   atlet99/github-actions-skill
   ```

3. Find **GitHub Actions Skill** in the plugin list and install it.

## Gemini CLI

```bash
gemini extensions install https://github.com/atlet99/github-actions-skill --ref v1.2.0
```

Update or switch to another version, then restart Gemini CLI:

```bash
gemini extensions uninstall github-actions-skill
gemini extensions install https://github.com/atlet99/github-actions-skill --ref v1.2.0
```

## Pi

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

## Kiro, Roo Code and other agents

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

## Without GitHub CLI

With Node.js:

```bash
npx skills add atlet99/github-actions-skill@v1.2.0
```

Or download `github-actions.skill` from the [latest release](https://github.com/atlet99/github-actions-skill/releases/latest) and unpack it (it is a ZIP archive) into `.agents/skills/`.

## About versions

- You get the latest [release](https://github.com/atlet99/github-actions-skill/releases), not the `main` branch. The exception is Pi, which follows `main` unless you add a tag. What changed is in the [changelog](../CHANGELOG.md).
- To roll back, replace `v1.2.0` in the command for your agent with any released tag.
- A marketplace added at a tag always installs that version. To return to the latest one, remove the marketplace and repeat the install commands.
- `marketplace remove` also deletes the installed plugin. If the marketplace was not added before, ignore its error.
- Version 1.0.0 named its marketplace `atlet99`, so its plugin is `github-actions-skill@atlet99`.

# Security

## Reporting a vulnerability

Use [private vulnerability reporting](https://github.com/atlet99/github-actions-skill/security/advisories/new). Please do not open a public issue.

## What the skill does on your machine

The skill is instructions plus two scripts. The scripts do not modify your files, and the skill ships no hooks, MCP servers or bundled dependencies.

| Component | Runs | Network |
| --- | --- | --- |
| `scripts/resolve_action.py` | `git ls-remote --tags`, ignoring the current repository's git config | `github.com`, or the host in `GITHUB_SERVER_URL` |
| `scripts/check.sh` | `actionlint`, `zizmor` and `gh actions-lock --verify`, if installed | Whatever `zizmor` and `gh` contact, using your existing credentials |
| `SKILL.md`, `references/` | Nothing | Links to GitHub documentation, for reference only |

The skill tells the agent to edit workflow files when you ask for it, and to get your consent before pushing tags, publishing, changing repository settings or widening permissions. These are instructions to a model, not an enforced boundary: keep your agent's own permission prompts and sandbox on.

The skill does not request pre-approved tools (`allowed-tools`).

## Installing safely

- Read `SKILL.md`, `references/` and `scripts/` before installing.
- Pin to a commit you have reviewed, and review the diff before updating.

## Guidance followed

The skill was written with these documents in mind. This is a self-assessment, not a certification:

- [Agent Skills specification](https://agentskills.io/specification)
- [OWASP Agentic Skills Top 10](https://owasp.org/projects/agentic-skills-top-10)
- [OWASP AI Agent Security Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/AI_Agent_Security_Cheat_Sheet.html)

The OWASP Universal Skill Format manifest, including its signature and content hash, is not provided: it is still a proposal and does not define how to compute or verify them.

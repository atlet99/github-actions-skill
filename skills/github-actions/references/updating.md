# Updating and pinning dependencies

## What to choose

| Situation | Method |
|---|---|
| github.com, and the team is ready to maintain a lockfile | **Lockfile** (best protection, covers transitive dependencies) |
| GHES, or a lockfile does not fit | **Full SHA** + version comment |
| Either way | **Dependabot** for updates |

Do not introduce a lockfile without consent: it changes the whole team's process.

## Lockfile (GA since October 28, 2026: Free, Team, Enterprise Cloud; not GHES)

```bash
gh extension install github/gh-actions-lock      # to update: gh extension upgrade gh-actions-lock
gh actions-lock                                  # all workflows
gh actions-lock .github/workflows/ci.yml         # one
gh actions-lock --verify                         # CI: check without changes
gh actions-lock --verify-local                   # pre-commit: coverage only, offline
```

- Creates `.github/workflows/actions.lock` (ref, SHA, owner and repository IDs). Do not edit it by hand.
- Rewrites `uses` to the exact version (`@v3` → `@v3.1.0`). Review the whole diff.
- Onboarded files do not need SHAs in the workflows themselves.
- **Does not cover reusable workflows** (`jobs.<id>.uses`): pin those by SHA. Their dependencies are covered by the lockfile of their own repository.
- The tool does not pin local `uses: ./…`. If such an action itself uses other actions, it reports `local-action` and writes nothing; `gh actions-lock --migrate-local-actions` converts the reference to `$/`.
- After onboarding, the organization's allowlist is matched by SHA rather than by tag; check this before committing.
- Run it again whenever `uses` changes. Dependabot updates the lockfile in the same PR but does not onboard new workflows by itself.

Responding to warnings:

| Message | Meaning | Action |
|---|---|---|
| `ref-moved` on `main`/`v3` | the branch or major tag moved forward | check the history, then `--relock` |
| an exact tag `vX.Y.Z` moved | suspicious | investigate, and only then `--relock` |
| history was rewritten | possible compromise | investigate; `--accept-moved` only by hand |
| `owner_id`/`repo_id` changed | a different repository under the same name | do not merge |

A lockfile protects against substitution but does not prove that the code itself is safe.

## Pinning by SHA

```yaml
- uses: actions/checkout@3d3c42e5aac5ba805825da76410c181273ba90b1 # v7.0.1
```

- Use the full SHA (40 characters) from the action's own repository, not a fork.
- Keep the comment on the same line: Dependabot uses it to update the version.
- To get it: `python3 scripts/resolve_action.py actions/checkout`. An annotated tag needs the commit SHA (`^{}`); the script handles this.
- **Important:** Dependabot vulnerability alerts are not created for actions pinned by SHA. Version updates keep working, so do not turn them off, and watch the advisories (ecosystem `actions`).

## Dependabot

Template: `assets/templates/dependabot.yml`.

- Since 2026 there is a **default 3-day cooldown** for version updates (it does not apply to security updates). This skill recommends 7 days: malicious releases are usually discovered by then.
- For `github-actions`, only `default-days` is supported, not `semver-*-days`.
- `directory: "/"` covers `.github/workflows` and the root `action.yml`; add composite actions in subdirectories through `directories`.
- Does not update `docker://` and local `./` references.
- Runs triggered by Dependabot get a read-only token and only Dependabot secrets.
- Do not set up auto-merge of action updates without review.

## Upgrading a major version

1. Find the new version: `resolve_action.py`.
2. Read the release notes of every major version you skipped: `gh release view vX.0.0 --repo owner/repo`.
3. Check the inputs/outputs in the new version's `action.yml` and the minimum runner version (for self-hosted).
4. Update one family per PR; update paired actions (`upload-artifact`/`download-artifact`) together.
5. Run it on a branch. Check deployment and release separately: a PR usually does not trigger them.

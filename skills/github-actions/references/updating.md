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
gh extension install github/gh-actions-lock --pin v0.5.1   # to update: reinstall with a newer --pin
gh actions-lock                                  # all workflows
gh actions-lock .github/workflows/ci.yml         # one
gh actions-lock --verify                         # CI: check without changes
gh actions-lock --verify-local                   # pre-commit: coverage only, offline
```

- Creates `.github/workflows/actions.lock` (ref, SHA, owner and repository IDs). Do not edit it by hand.
- May rewrite a partial ref in `uses` to the exact tag (`@v3` → `@v3.1.0`); `--no-narrow` keeps it as written. Review the whole diff.
- Onboarded files do not need SHAs in the workflows themselves.
- **Does not cover reusable workflows** (`jobs.<id>.uses`): pin those by SHA. Their dependencies are covered by the lockfile of their own repository.
- The tool does not pin local `uses: ./…`. If such an action itself uses other actions, it reports `local-action` and writes nothing; `gh actions-lock --migrate-local-actions` converts the reference to `$/`.
- After onboarding, the organization's allowlist is matched by SHA rather than by tag; check this before committing.
- Run it again whenever `uses` changes. Dependabot updates the lockfile in the same PR but does not onboard new workflows by itself.

Responding to warnings:

| Message | Meaning | Action |
|---|---|---|
| `ref-moved` on `main`/`v3` | the branch or major tag moved forward | check the history, then `--relock` |
| error: an exact tag `vX.Y.Z` moved | suspicious | investigate, and only then `--relock` |
| error: history was rewritten | possible compromise | investigate; `--accept-moved` only by hand |
| `owner_id`/`repo_id` changed in the lockfile diff | a different repository under the same name | do not merge |

A lockfile protects against substitution but does not prove that the code itself is safe.

## Pinning by SHA

```yaml
- uses: actions/checkout@3d3c42e5aac5ba805825da76410c181273ba90b1 # v7.0.1
```

- Use the full SHA (40 characters) from the action's own repository, not a fork.
- Keep the comment on the same line: Dependabot uses it to update the version.
- To get it, follow "Resolving a tag to a SHA" below.
- **Important:** Dependabot vulnerability alerts are not created for actions pinned by SHA. Version updates keep working, so do not turn them off, and watch the advisories (ecosystem `actions`).

## Resolving a tag to a SHA

Use the first method that is available. All of them go from the tag to the commit in the action's own repository.

**1. Bundled script** (needs `python3` and `git`; a token is optional). Finds the newest safe version and prints a ready `uses:` value. It skips versions with a known advisory, and releases younger than 7 days while an older safe one exists:

```bash
python3 scripts/resolve_action.py actions/checkout            # newest version
python3 scripts/resolve_action.py actions/checkout@v7         # newest within v7
python3 scripts/resolve_action.py actions/checkout@v7.0.1     # this exact version
python3 scripts/resolve_action.py --verify .github            # check the pins already in the files
```

Exit code 0 means safe, 1 unsafe or wrong, 2 not checked. Read the reasons on stderr. On 2, tell the user that advisories were not checked; if the API rate limit is the cause, suggest setting `GH_TOKEN`. Methods 2 and 3 check neither advisories nor age.

**2. `gh`** (needs authentication, works for private repositories):

```bash
repo=github/codeql-action tag=v4.39.7
sha="$(gh api "repos/$repo/commits/refs/tags/$tag" --jq .sha)" &&
  [[ "$sha" =~ ^[0-9a-f]{40}$ ]] && echo "uses: $repo@$sha # $tag"
```

**3. `git` only:**

```bash
repo=github/codeql-action tag=v4.39.7
git ls-remote --exit-code "https://github.com/$repo.git" "refs/tags/$tag" "refs/tags/$tag^{}"
```

Two lines mean an annotated tag: take the SHA from the `^{}` line. One line means a lightweight tag: take that SHA.

For an action in a subdirectory (`github/codeql-action/init`), query the repository (`github/codeql-action`) and keep the path in `uses:`.

What goes wrong:

- **SHA of the tag object.** For an annotated tag, `gh api repos/OWNER/REPO/git/ref/tags/TAG` returns the tag object, not the commit. Check `.object.type`, or use the command above.
- **`commits/tags/TAG` without `refs/`** fails with HTTP 422 on annotated tags.
- **The "Latest" release** is not always the action: `github/codeql-action` also publishes `codeql-bundle-*` releases. Choose the highest stable `vX.Y.Z` tag, as the script does.
- **Error output taken for a SHA.** On an HTTP error `gh api --jq` prints the JSON error to stdout. Check the exit code and that the value is 40 hexadecimal characters.
- **Checking only that a SHA exists.** GitHub also serves commits from forks through the parent repository, so `commits/SHA` succeeding proves nothing. Always resolve the tag and compare.

To verify existing pins, run the script with `--verify`, or resolve the exact version from the comment and compare the SHAs. If they differ, the SHA or the comment is wrong, or the tag was moved: do not replace the SHA silently, tell the user.

If no method works (no network, private repository), do not invent a SHA: leave the line unchanged and say so.

## Dependabot

Template: `assets/templates/dependabot.yml`.

- Since 2026 there is a **default 3-day cooldown** for version updates (it does not apply to security updates). This skill recommends 7 days: malicious releases are usually discovered by then.
- For `github-actions`, only `default-days` is supported, not `semver-*-days`.
- `directory: "/"` covers `.github/workflows` and the root `action.yml`; add composite actions in subdirectories through `directories`.
- Updates reusable workflow references too. Does not update `docker://` and local `./` references.
- Runs triggered by Dependabot get a read-only token and only Dependabot secrets.
- Do not set up auto-merge of action updates without review.

## Upgrading a major version

1. Find the new version: `resolve_action.py`.
2. Read the release notes of every major version you skipped: `gh release view vX.0.0 --repo owner/repo`.
3. Check the inputs/outputs in the new version's `action.yml` and the minimum runner version (for self-hosted).
4. Update one family per PR; update paired actions (`upload-artifact`/`download-artifact`) together.
5. Run it on a branch. Check deployment and release separately: a PR usually does not trigger them.

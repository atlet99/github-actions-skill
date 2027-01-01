# Versioning, tags and releases

## SemVer

`vMAJOR.MINOR.PATCH`:

- **MAJOR**: a breaking change. An input/output was removed or renamed, a default changed, new `permissions` are needed, or the runtime changed (for example `node20` → `node24`).
- **MINOR**: a new backward-compatible feature.
- **PATCH**: a fix.

Pre-releases: `v2.0.0-rc.1`; the release is marked as pre-release and the major tag does not move.

## Two kinds of tags

| Tag | Example | Changes? | GitHub Release |
|---|---|---|---|
| Exact | `v1.4.2` | never | yes, preferably immutable |
| Floating | `v1`, `v1.4` | moved to the latest compatible release | **no** |

Never attach floating tags to releases: an immutable release locks its tag forever.

## Immutable releases

Enabled in the repository or organization settings. Applies only to releases published after that. The files and the tag of such a release are locked: the tag can be deleted only after the release, and its name can never be reused. The title and notes stay editable. A release attestation is created.

Order: **draft → attach all files → publish.** To verify: `gh release verify v1.4.2`, `gh release verify-asset v1.4.2 ./file`.

If you made a mistake, release the next patch instead of rewriting the version.

## Releasing your own action

1. Develop in branches, open a PR to `main`, test on the PR.
2. For a JavaScript action, the built `dist/` must be in the commit that gets tagged (check in CI that it matches the sources), or be built in a release branch.
3. README: `uses:` examples with a SHA, a table of inputs/outputs, the `permissions` needed.
4. Tag `v1.4.2` → release → move `v1` and `v1.4`. `assets/templates/release-action.yml` does this.
5. Do not move `v1` backwards when releasing a patch for an older minor line (the template handles this).

Manually (only with the user's consent):

```bash
git tag -a v1.4.2 -m "v1.4.2" && git push origin v1.4.2
gh release create v1.4.2 --verify-tag --generate-notes
git tag -f v1 'v1.4.2^{}' && git push -f origin refs/tags/v1
```

Push a specific tag. `git push -f --tags` overwrites all tags at once.

## Reusable workflows

Version them the same way as actions. On the caller's side:

```yaml
jobs:
  build:
    uses: my-org/ci/.github/workflows/reusable-build.yml@<40-character SHA> # v2.3.0
```

The lockfile does not cover reusable workflows, so a SHA is mandatory here for external repositories. Keep a separate lockfile in the repository that hosts the workflow. Inside it, reference your own actions through `$/`, which always means the same commit.

## Application and artifact versions

- Release on tag: `on.push.tags: ['v[0-9]+.[0-9]+.[0-9]+']`.
- Release notes: `--generate-notes`, categories in `.github/release.yml`.
- Automation based on Conventional Commits: `googleapis/release-please-action`.
- A release created with `GITHUB_TOKEN` **does not trigger** other workflows (`on: release` will not fire). Publish in the same workflow through `needs`. The exceptions are `workflow_dispatch`, `repository_dispatch`, and `pull_request` runs, which wait for approval.
- Docker: tags `1.4.2`, `1.4`, `1`, `sha-<commit>` (`docker/metadata-action`); deploy by digest, not by `latest`.
- Publishing to npm, PyPI and the like: trusted publishing through OIDC instead of tokens. For npm it needs `id-token: write`, npm 11.5.1+, Node.js 22.14+ and a GitHub-hosted runner. npm plans to end direct publishing with tokens that bypass 2FA on February 28, 2027.

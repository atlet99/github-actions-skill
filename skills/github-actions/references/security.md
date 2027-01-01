# Security

## Contents
1. GITHUB_TOKEN permissions
2. Script injection
3. pull_request_target and workflow_run
4. Secrets
5. OIDC
6. Cache
7. Supply chain and attestations
8. Self-hosted runners
9. Settings a human enables
10. Review checklist

## 1. GITHUB_TOKEN permissions

```yaml
permissions: {}
jobs:
  test:
    permissions:
      contents: read
```

If at least one scope is specified, all unspecified ones become `none`. Do not use `write-all`. Common scopes: `contents`, `pull-requests`, `issues`, `packages`, `id-token`, `attestations`, `artifact-metadata`, `security-events`, `deployments`, `vulnerability-alerts` (read only).

For access to other repositories, use a GitHub App token (`actions/create-github-app-token`) with minimal permissions, not a personal PAT. December 2026: federation for GitHub Apps entered public preview, letting an app authenticate through OIDC without a private key.

## 2. Script injection

Untrusted data: `github.event.*` (title, body, label, `head.ref`, commit message, email, author name), `github.head_ref`, inputs from external callers, the contents of other people's artifacts.

```yaml
# VULNERABLE
- run: echo "${{ github.event.pull_request.title }}"

# SAFE
- env:
    TITLE: ${{ github.event.pull_request.title }}
  run: echo "$TITLE"
```

The same goes for `actions/github-script`: read `process.env.TITLE` or `context.payload`, do not interpolate into `script:`. Better still, pass the value to an action through `with:` so that no shell is involved at all.

## 3. pull_request_target and workflow_run

Both run with the token and secrets of the base repository.

- **Since December 2, 2026** `pull_request_target` is blocked by default in all public repositories (Free, Team, Enterprise Cloud) until an Actions policy explicitly allows the event (workflow execution protections). Private and internal repositories are not affected. If a workflow "stopped running", look at Policy insights.
- `actions/checkout` v7 (and the updated major tags of older versions, except v1) refuses to check out fork PR code in these events. The bypass is `allow-unsafe-pr-checkout: true`. The protection does not cover `git fetch`, `gh pr checkout` or downloaded artifacts.
- Older checkout versions pinned to a SHA or an exact version did not receive the protection; update them.

Order of preference:
1. Is `pull_request` enough? Use it (read-only token, no secrets).
2. Need to comment on a PR or add a label without running code: `pull_request_target`, narrow permissions, no checkout of the PR code.
3. Need to run PR code and then do something privileged: two stages. `pull_request` builds and uploads an artifact, `workflow_run` reads it **as data** (check the format, do not execute it, verify the PR number).

It is dangerous even without an obvious build: `npm install`, `make`, and linter and test configs all execute code from the PR. The same applies to `issue_comment` ("/deploy" from anyone): check the author and use a specific SHA.

## 4. Secrets

- One secret, one value. A JSON/YAML blob in a secret is masked poorly.
- Mask derived values (base64, JWT): `echo "::add-mask::$VALUE"`.
- Pass a secret in the `env` of the specific step, not of the whole job or workflow. Do not pass it as a command-line argument.
- Keep deployment secrets in an environment with required reviewers and branch restrictions.
- If a secret reached a log, delete the log **and** rotate the secret.
- Secret scanning of Actions logs is available (GA, December 2026) when the feature is enabled; old logs are not scanned.
- `toJSON(secrets)`: never.

## 5. OIDC

```yaml
permissions:
  contents: read
  id-token: write      # only in the job that talks to the cloud
```

In the cloud trust policy, always restrict `aud` and `sub` to a specific repository and branch or environment. No wildcard across the whole owner.

**The `sub` format has changed.** Repositories created, renamed or transferred after July 15, 2026 use immutable IDs:

```
repo:octo-org@123456/octo-repo@456789:ref:refs/heads/main
repo:octo-org@123456/octo-repo@456789:environment:production
```

Older repositories keep the previous format until they enable the new one. Before configuring a trust policy, find out the actual format (the repository's OIDC settings); do not guess. GHES does not have the new format.

## 6. Cache

Untrusted triggers get read-only access to the default branch cache by default (since June 2026). Since September 2026 access is set explicitly with `cache-mode` at workflow or job level:

| Value | Restore | Save |
|---|---|---|
| `read` | yes | no |
| `write` | yes | yes |
| `write-only` | no | yes |
| `none` | no | no |

- `write`/`write-only` on an untrusted trigger removes the protection against cache poisoning; do not do it.
- Releases and deployments: `cache-mode: none`. For `setup-node`, also `package-manager-cache: false`: it enables the cache by itself if `package.json` has `packageManager` set to npm.
- When calling a reusable workflow from an untrusted trigger, set `cache-mode: read` on the calling job: otherwise the called workflow can request `write` itself.
- Do not put secrets in the cache.

## 7. Supply chain and attestations

- Pinning dependencies: see `references/updating.md`.
- Read a new action's code before adding it; prefer the `gh` CLI and 5 lines of shell to a third-party action for something trivial.
- Pin images too: `image: postgres:17@sha256:...`, `docker://...@sha256:...`.
- Do not use `curl | bash` with floating URLs; pin the version and verify the checksum.
- Provenance for artifacts:

```yaml
permissions:
  contents: read
  id-token: write
  attestations: write
steps:
  - uses: actions/attest@<SHA> # v4
    with:
      subject-path: dist/app.tar.gz
```

Verification by the consumer: `gh attestation verify dist/app.tar.gz --repo OWNER/REPO`. An attestation proves origin, not safety. Private repositories need GitHub Enterprise Cloud.

## 8. Self-hosted runners

- Do not use them in public repositories: any fork PR can compromise the machine.
- Only ephemeral / JIT (one job, one clean machine), runner groups, no access to the internal network or cloud metadata.
- Node 24 does not work on macOS 13.4 and below or on ARM32.
- GitHub is introducing a minimum runner version; keep auto-update on.

## 9. Settings a human enables

Suggest these, but do not change them yourself:
- Default `GITHUB_TOKEN` set to read-only; forbid Actions to create and approve PRs.
- Require actions to be pinned to a full-length commit SHA; a list of allowed actions.
- Workflow execution protections: who can trigger runs and with which events; Require lockfile (start with Evaluate mode, which is only in Enterprise Cloud).
- CODEOWNERS for `.github/workflows/`, `.github/actions/`, `actions.lock`.
- CodeQL for the `actions` language, Dependabot, dependency review, OpenSSF Scorecard.
- Immutable releases.

## 10. Review checklist

- [ ] `permissions` are set and minimal
- [ ] All external `uses` are pinned
- [ ] No `${{ }}` with external data in `run`/`script`
- [ ] No PR code executed in a privileged context
- [ ] `persist-credentials: false`
- [ ] Secrets passed explicitly, at step level; no `secrets: inherit`
- [ ] OIDC instead of keys, `sub` restricted
- [ ] No cache writes from untrusted triggers, no cache in releases
- [ ] `timeout-minutes`, `concurrency`
- [ ] Self-hosted runners not reachable from fork PRs

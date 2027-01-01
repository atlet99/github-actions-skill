# Platform: changes and version snapshot as of 2027-01-01

If more than a month has passed since this date, or something does not behave as described, check https://github.blog/changelog/label/actions/ and the documentation.

## Main changes of 2026

| When | Change |
|---|---|
| Jan | `case` expression function |
| Mar | `timezone` for `schedule`; `environment.deployment: false` |
| Apr | at most 50 re-runs of a workflow run |
| May | `concurrency.queue: max` |
| Jun | `parallel`/`background` steps; read-only cache for untrusted triggers; checkout protection in `pull_request_target`; execution policies (actors/events) |
| Jul | `$/` for referencing your own repository; new OIDC `sub` for new repositories |
| Sep | `cache-mode`; Node 20 removed; workflow execution protections GA; `vulnerability-alerts` permission; `job.workflow_ref`, `job.workflow_sha` and others |
| Oct | dependency lockfile GA; `ubuntu-latest` began moving to 26.04; macOS 14 being retired |
| Nov–Dec | end of ARM32 support on Linux/Windows (by December 8) |
| Dec | `pull_request_target` blocked by default in public repositories; secret scanning of logs; OIDC federation for GitHub Apps (preview) |

## Runner labels

- `ubuntu-latest` → 26.04 (moved October 19 – November 19, 2026). If you need the previous system, use `ubuntu-24.04`.
- `ubuntu-26.04`, `ubuntu-26.04-arm`, `ubuntu-slim` (1 vCPU, light tasks).
- `windows-latest` / `windows-2025` (image with VS2026).
- `macos-latest` = `macos-26`; Intel: `macos-26-intel`.

Where reproducibility matters (releases, binary builds), specify an exact version rather than `-latest`.

## Version snapshot (for orientation; check again before use)

| Action | Version | Commit SHA |
|---|---|---|
| actions/checkout | v7.0.1 | `3d3c42e5aac5ba805825da76410c181273ba90b1` |
| actions/setup-node | v7.2.0 | `8fccf151e3ba8038c300f83b40c8fd1e94f9c5ce` |
| actions/setup-python | v7.1.0 | `6d4fd22b20465ccc0f7354476588e8df7c9ca0e0` |
| actions/setup-go | v7.1.0 | `d8cbb8045d7f43706b9177cceb36c1f91a6644d5` |
| actions/setup-java | v6.3.0 | `d1374f8ac74474200d16ef8ecee22c7ae7a51880` |
| actions/setup-dotnet | v6.1.0 | `0f4a354dd5547a28c70b7853dbd95d5b67886e73` |
| actions/cache | v6.1.0 | `55cc8345863c7cc4c66a329aec7e433d2d1c52a9` |
| actions/upload-artifact | v7.0.2 | `cf430e030ddbb5b0abf93d22962f4752f3646cd9` |
| actions/download-artifact | v8.0.2 | `9000827ccba6bdab643e8b6fd33ac0654aef8333` |
| actions/github-script | v9.0.0 | `3a2844b7e9c422d3c10d287c895573f7108da1b3` |
| actions/attest | v4.2.2 | `1e69f48acb82d1966a394da916b4c1698aa569d6` |
| actions/dependency-review-action | v5.0.1 | `bbc44d14a204704ccc493733616cd1e93a0321ec` |
| actions/create-github-app-token | v3.5.0 | `acaece7d8da19e4b5d04e168913c70a76932682e` |
| docker/setup-buildx-action | v4.4.1 | `f87e5991a6d7451dcb8d9637bfbc97413f497069` |
| docker/login-action | v4.8.0 | `8aa5831fb8d48d8f76594c7ddde61ae58019f550` |
| docker/build-push-action | v7.4.0 | `c3c9e263c25d99ce0380d002d59b67737d91b0dc` |
| docker/metadata-action | v6.2.0 | `dc802804100637a589fabce1cb79ff13a1411302` |
| aws-actions/configure-aws-credentials | v6.3.3 | `789683517d297d8e6dae7a179e3ab5483a61a739` |
| google-github-actions/auth | v3.1.0 | `9f7340860df7cdfaba9f643d21e26ff0024a5e77` |
| azure/login | v3.1.1 | `dd104cccd42cbd608de2c6d3d0c5822097a29b4e` |

Examples in GitHub's own documentation lag behind in places (`checkout@v6`, `cache@v4`); do not take them as current versions.

## Sources

- https://docs.github.com/en/actions/reference/workflows-and-actions/workflow-syntax
- https://docs.github.com/en/actions/reference/security/secure-use
- https://docs.github.com/en/actions/reference/security/securely-using-pull_request_target
- https://docs.github.com/en/actions/concepts/security/workflow-dependency-lockfiles
- https://docs.github.com/en/actions/reference/security/oidc
- https://docs.github.com/en/code-security/reference/supply-chain-security/dependabot-options-reference

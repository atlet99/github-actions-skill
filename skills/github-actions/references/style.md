# Workflow and action style

Composite actions, nesting and reusable workflows are in `references/reuse.md`.

## Contents
1. Files and names
2. Key order
3. Steps and scripts
4. Triggers
5. Readable runs
6. Recent syntax

## 1. Files and names

These are conventions of this skill, not GitHub requirements. If the project has its own, follow those.

- Workflows: `.github/workflows/`, `.yml` extension, kebab-case name describing the purpose: `ci.yml`, `deploy-production.yml`, `release.yml`. Reusable ones get the `reusable-` prefix. Subdirectories inside `workflows/` are not supported.
- Your own actions: `.github/actions/<name>/action.yml`, the name says what it does: `setup-node-project`. Use `action.yml`, not `action.yaml`.
- Give every `write` permission and `id-token` a short comment saying why it is needed.
- `name:` on the workflow, each job and every non-trivial step. Short, starting with a verb: `Build image`.
- Job and step IDs in kebab-case: `build-image`. Same for outputs and inputs. An ID starts with a letter or `_`. Give an `id` only to steps whose outputs are used.
- Quote strings that YAML would read as something else: versions (`'3.10'` becomes 3.1 without quotes), globs starting with `*`, `cron`. Single quotes by default; inside `${{ }}` only single quotes work.
- Environment variables and secrets in `UPPER_SNAKE_CASE`.
- Add `run-name:` for manual runs and deployments, so the list shows what went where.

## 2. Key order

Workflow: `name` → `run-name` → `on` → `permissions` → `concurrency` → `env` → `defaults` → `jobs`.

Job: `name` → `needs` → `if` → `runs-on` → `permissions` → `environment` → `concurrency` → `timeout-minutes` → `strategy` → `env` → `outputs` → `steps`.

Step: `name` → `id` → `if` → `uses`/`run` → `with` → `env`.

Indent with 2 spaces, with a blank line between jobs and between steps. Declare `env` at the narrowest level that needs it.

## 3. Steps and scripts

- Set `shell: bash` explicitly (or `defaults.run.shell: bash`): this turns on `pipefail`. Without it a failure on the left side of a pipe is hidden.
- Move long scripts (over ~15 lines) to a file in `scripts/` and call it: they can then be checked with shellcheck and run locally.
- Outputs: `echo "name=value" >> "$GITHUB_OUTPUT"`. Variables for later steps: `$GITHUB_ENV`. Summary: `$GITHUB_STEP_SUMMARY`. Do not use `::set-output`.
- Write multiline values with a heredoc delimiter that is unique, and unguessable if the content comes from outside. Do not write unchecked data to `$GITHUB_ENV` or `$GITHUB_PATH`.
- `continue-on-error: true` only with a comment explaining why failure is acceptable.
- In `if:`, put the whole condition inside one `${{ }}` or use none. Text outside it, as in `if: ${{ a }} && b`, makes a string, which is always true.
- An `if` that starts with a negation needs `${{ }}`: YAML reads a leading exclamation mark as a tag. Comparison of strings ignores case. The `secrets` context is not available in `if`; in a job's `if`, `env` is not available either.
- To choose a value, use `case(condition, value, ..., default)`. The old `a && b || c` returns `c` when `b` is empty or `false`.
- `if: always()` for reports and cleanup; to skip the step after cancellation, use `if: ${{ !cancelled() }}`.

## 4. Triggers

- Filter by `branches`, `paths` and `types` to save minutes. Note: a workflow skipped by `paths` leaves a required check Pending, so for required checks filter inside the workflow: a job skipped by `if` reports success.
- `push` without a branch filter together with `pull_request` causes duplicate runs.
- `workflow_dispatch.inputs`: with `type`, `description` and `default`.
- `schedule` supports IANA time zones. Do not schedule at the top of the hour: peak load delays the start. In public repositories schedules are disabled after 60 days without activity.

```yaml
on:
  schedule:
    - cron: '17 8 * * 1-5'
      timezone: 'Asia/Almaty'
```

## 5. Readable runs

What a person sees in the pull request and the log matters as much as the YAML.

- Job names are what required checks match. Keep them stable, unique across workflows and short: `Test (Node 24)`. Renaming a job breaks the branch rule.
- Without `name`, a `run` step shows its command, which is hard to scan. Name the result, not the tool: `Publish package`, not `Run script`.
- One step does one thing, so that a red step explains the failure by itself.
- Point to the problem: `echo "::error file=app.js,line=10,title=Lint::message"` shows it in the diff. Also `::warning` and `::notice`.
- Wrap long output in `::group::Title` and `::endgroup::`. Put results for people into `$GITHUB_STEP_SUMMARY` as Markdown (up to 1 MiB per step).
- Comments explain why: an unusual flag, a workaround with a link to the issue, a permission. Do not retell the step name.

**One required check for many jobs.** A matrix or optional jobs are easier to require through a final job:

```yaml
all-green:
  name: All checks passed
  needs: [lint, test]
  if: ${{ always() }}         # without it, a failed job skips this one, and skipped counts as success
  runs-on: ubuntu-slim
  permissions: {}
  timeout-minutes: 5
  steps:
    - name: Check results
      if: ${{ contains(needs.*.result, 'failure') || contains(needs.*.result, 'cancelled') }}
      run: exit 1
```

## 6. Recent syntax

`actionlint` 1.7.12 (the latest as of 2027-01-01) does **not yet know** `$/`, `parallel`, `background`, `cache-mode`, `concurrency.queue` or the `ubuntu-26.04` label. Such linter errors are false: do not "fix" working syntax to please the linter. `scripts/check.sh` filters out most of them.

**Parallel and background steps** (not inside a composite action; up to 10 at once):

```yaml
- parallel:
    - run: npm run lint
    - run: npm run typecheck

- id: server
  run: npm start
  background: true
- run: npm run test:e2e
- cancel: server          # also available: wait: <id> and wait-all:
```

Outputs of a background step are available only after `wait`/`wait-all`. `wait`, `wait-all` and `cancel` do not support `if`.

**Queueing instead of replacement.** By default only one run waits in a concurrency group, and a new one replaces it:

```yaml
concurrency:
  group: deploy-production
  queue: max              # up to 100 waiting; incompatible with cancel-in-progress: true
```

Queue order is not strictly guaranteed.

**Environment without a deployment record** (secrets and variables only):

```yaml
environment:
  name: staging
  deployment: false       # does not work with custom deployment protection rules
```

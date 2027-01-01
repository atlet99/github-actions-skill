# Reuse: composite actions, nesting, reusable workflows

## Contents
1. What to choose
2. How to write `uses`
3. Composite actions
4. Nested actions
5. Reusable workflows

## 1. What to choose

| What repeats | Tool |
|---|---|
| Several steps within a job | composite action |
| Whole jobs with their own runners, environments, secrets | reusable workflow |
| One block within a single file | YAML anchors (in moderation) |

Extract on the second or third real repetition, not in advance. Every level hides steps from the reader, so prefer one level of nesting, two at most.

| | Composite action | Reusable workflow |
|---|---|---|
| Called from | a step | a job |
| Contains | steps only, on the caller's runner | one or more jobs with their own `runs-on` |
| Secrets | no `secrets` context: pass through `inputs` | declared in `on.workflow_call.secrets` |
| In the log | one step | every job and step |
| Location | any directory with `action.yml` | a file directly in `.github/workflows/` |

## 2. How to write `uses`

| Form | Resolves to | Use for |
|---|---|---|
| `$/.github/actions/setup` | the repository **of the file it is written in**, at the running commit; no checkout | your own actions and workflows |
| `owner/repo@<SHA> # vX.Y.Z` | that repository | external actions |
| `owner/repo/path@<SHA> # vX.Y.Z` | an action in a subdirectory | several actions in one repository |
| `owner/repo/.github/workflows/build.yml@<SHA> # vX.Y.Z` | a reusable workflow | external workflows, in `jobs.<id>.uses` |
| `./.github/actions/setup` | the runner's working directory | GHES, or an action changed during the job |
| `docker://image@sha256:<digest>` | a container image | rarely; Dependabot does not update it |

- `$/` takes no `@ref`. It is not available on GHES and needs runner 2.336.0 or newer on self-hosted machines.
- `./` in a step needs a checkout first. After checking out someone else's code, it runs someone else's action.
- In `jobs.<id>.uses`, both `$/` and `./` mean the commit of the caller, without a checkout.
- `uses` does not accept expressions. To choose between actions, write two steps with `if`.
- Another private repository is reachable only if it allows this: its Settings → Actions → General → Access. People with access to the calling repository then see the logs of those actions.

## 3. Composite actions

Template: `assets/templates/composite-action.yml`. Location: `.github/actions/<name>/action.yml`; give an action meant for others its own repository.

```yaml
name: Build image
description: Build the image and return its digest. Check out the repository first.

inputs:
  image-name:
    description: Image name without a tag
    required: true

outputs:
  digest:
    description: Digest of the built image
    value: ${{ steps.build.outputs.digest }}

runs:
  using: composite
  steps:
    - name: Build image
      id: build
      shell: bash
      env:
        IMAGE_NAME: ${{ inputs.image-name }}
      run: |
        : "${IMAGE_NAME:?image-name is required}"
        "$GITHUB_ACTION_PATH/build.sh" "$IMAGE_NAME"
```

- `name` and `description` are required. In the description, say what must happen before the call: a checkout, a login.
- `required: true` is **not enforced**: check the value yourself, as above.
- Inputs arrive as strings. Compare `inputs.push == 'true'`; a bare `if: inputs.push` is true for `'false'` as well.
- Inputs do not become `INPUT_*` variables by themselves. Pass them through `env`, never inline in `run`.
- Every `run` needs `shell`. An output needs `value`, or it stays empty.
- Call bundled files through `$GITHUB_ACTION_PATH`. A relative path points at the caller's repository.
- A step supports only `name`, `id`, `if`, `uses`, `with`, `run`, `shell`, `env`, `working-directory` and `continue-on-error`. There is no `timeout-minutes`, `defaults`, `permissions`, `parallel` or `background`: set the timeout and permissions in the calling job and document them.
- There is no `post` step. For cleanup, add a last step with `if: ${{ always() }}`, or write a JavaScript action.
- Retire an input with `deprecationMessage`, and remove it in the next major version.
- Wrap long logs in `::group::Title` and `::endgroup::`: the whole action is one step in the log.

## 4. Nested actions

A composite action can call other actions, up to 10 levels deep.

```yaml
# .github/actions/release/action.yml in my-org/actions
runs:
  using: composite
  steps:
    - name: Set up tools
      uses: $/.github/actions/setup-tools # my-org/actions, same commit
    - name: Log in to registry
      uses: docker/login-action@<40-character SHA> # vX.Y.Z
      with:
        username: ${{ inputs.username }}
        password: ${{ inputs.password }}
```

- Between actions of one repository use `$/`. It stays correct when another repository calls the outer action, and all parts come from one commit. `./` there would look in the **caller's** working directory and fail, or run a different action.
- On GHES, use `owner/repo/path@<SHA>` instead.
- Pin nested external actions by SHA. The caller's SHA fixes only the outer `action.yml`; a tag inside it can still move. A lockfile covers nested actions as well.
- Pass each input and secret down explicitly, and return outputs up through `outputs.<id>.value` at every level. Nothing is inherited.
- Nested actions run with the token and permissions of the job. List what they need in the outer README.
- Dependabot reads composite actions only in the directories it is given: see `assets/templates/dependabot.yml`.

## 5. Reusable workflows

Template: `assets/templates/reusable-build.yml`.

- Limits on github.com: 10 levels including the caller, 50 unique workflows per caller file, no loops.
- Workflow-level `env` is not passed in either direction; use `inputs`, `outputs` and `vars`.
- Permissions can only be kept or narrowed along the chain. A job that needs more than the caller grants fails.
- Secrets reach only the workflow called directly. For the next level, pass them again by name.
- A calling job has no `steps`, `runs-on` or `timeout-minutes`: set those in the called workflow.
- Give `type` and `description` to every input, and `description` to every output and secret.

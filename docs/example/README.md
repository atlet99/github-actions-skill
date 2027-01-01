# Example: fixing an unsafe workflow

[`before.yml`](before.yml) was written for this example with common mistakes. [`after.yml`](after.yml) is what the agent produced, unedited.

| | |
| :--- | :--- |
| Date | 2027-01-02 |
| Agent | Claude Code subagent, Claude Sonnet, one run |
| Skill | 1.2.0 |
| Project | `package.json`, a lockfile, `Dockerfile` and this one workflow |
| Request | “Review .github/workflows for security problems and fix them. Keep a single ci.yml that tests pull requests and publishes the image from main.” |

## Result

Checked with `zizmor --offline`:

| | Before | After |
| :--- | ---: | ---: |
| High | 7 | 0 |
| Medium | 5 | 0 |

`resolve_action.py --verify` confirmed that all four actions in `after.yml` are pinned to the commits of their versions, without known advisories.

## Limits

- This shows a result with the skill. It is not a comparison with an agent without it.
- The agent was told to read the skill, and its session also contained the contributor rules of this repository.
- `check.sh` could not run in that session, so the checks above were made afterwards. The workflow was not run on GitHub.
- The agent did not name most steps, although the skill asks for it, and kept the `latest` image tag.
- Versions are those of the date above. Do not copy them: ask your agent for current ones.

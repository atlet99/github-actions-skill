#!/usr/bin/env python3
"""Print the latest release tag and commit SHA of actions, ready to paste into `uses:`.

Usage:
  resolve_action.py actions/checkout docker/login-action@v3 github/codeql-action/init

`@vN` or `@vN.M` limits the search to that release line. Reads tags with
`git ls-remote`, so it needs git and network access, but no GitHub token.
Only stable vX.Y.Z tags are considered. A tag is not always a published
release: check the release notes before upgrading.
"""

import os
import re
import subprocess
import sys

SPEC = re.compile(
    r"^(?P<repo>[A-Za-z0-9][A-Za-z0-9-]*/[A-Za-z0-9_.-]+)"
    r"(?P<path>(?:/[A-Za-z0-9_.-]+)*)"
    r"(?:@(?P<line>v\d+(?:\.\d+){0,2}))?$"
)
STABLE = re.compile(r"^v?(\d+)\.(\d+)\.(\d+)$")


def list_tags(repo):
    host = os.environ.get("GITHUB_SERVER_URL", "https://github.com").rstrip("/")
    result = subprocess.run(
        ["git", "ls-remote", "--tags", f"{host}/{repo}.git"],
        capture_output=True,
        text=True,
        timeout=60,
        # GIT_DIR: ignore the current repository's config, which may be untrusted.
        env={**os.environ, "GIT_TERMINAL_PROMPT": "0", "GIT_DIR": os.devnull},
    )
    if result.returncode != 0:
        reason = result.stderr.strip() or "git ls-remote failed"
        raise RuntimeError(f"cannot read tags (wrong name, private repo or no network): {reason}")
    tags = {}
    for line in result.stdout.splitlines():
        sha, ref = line.split("\t", 1)
        name = ref[len("refs/tags/") :]
        if name.endswith("^{}"):  # annotated tag: this is the commit SHA
            tags[name[:-3]] = sha
        else:
            tags.setdefault(name, sha)
    return tags


def resolve(spec):
    match = SPEC.match(spec)
    if not match:
        raise RuntimeError("expected owner/repo[/path][@vN]")
    repo, path, line = match["repo"], match["path"], match["line"]
    tags = list_tags(repo)
    versions = []
    for name, sha in tags.items():
        parts = STABLE.match(name)
        if not parts:
            continue
        if line:
            wanted = line[1:].split(".")
            if list(parts.groups())[: len(wanted)] != wanted:
                continue
        versions.append((tuple(map(int, parts.groups())), name, sha))
    if not versions:
        raise RuntimeError("no stable vX.Y.Z tags found")
    _, name, sha = max(versions)
    return f"uses: {repo}{path}@{sha} # {name}"


def main(argv):
    if not argv or argv[0] in ("-h", "--help"):
        print(__doc__)
        return 0 if argv else 2
    failed = False
    for spec in argv:
        try:
            print(resolve(spec))
        except (RuntimeError, subprocess.TimeoutExpired) as error:
            print(f"{spec}: {error}", file=sys.stderr)
            failed = True
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))

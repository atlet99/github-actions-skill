#!/usr/bin/env bash
# Check workflows of the repository in the current directory (or in $1).
# Runs whichever tools are installed; changes no files.
#   actionlint          syntax and expressions
#   zizmor              security audit
#   gh actions-lock     lockfile verification (only if actions.lock exists)
# Exit code: 0 clean, 1 findings, 2 nothing could be checked.
set -uo pipefail

case "${1:-}" in
  -h | --help)
    echo "Usage: check.sh [REPO_DIR]   (default: current directory)"
    echo "Runs actionlint, zizmor and gh actions-lock --verify, whichever are installed."
    echo "Exit code: 0 clean, 1 findings, 2 nothing could be checked."
    exit 0
    ;;
esac

cd -- "${1:-.}" || exit 2
if [ ! -d .github/workflows ] && [ ! -f action.yml ] && [ ! -f action.yaml ]; then
  echo "No .github/workflows or action.yml here" >&2
  exit 2
fi

ran=0
failed=0

if command -v actionlint > /dev/null 2>&1; then
  if [ -d .github/workflows ]; then
    echo "== actionlint"
    # Pass files explicitly so that it also works outside a git repository.
    shopt -s nullglob
    files=(.github/workflows/*.yml .github/workflows/*.yaml)
    shopt -u nullglob
    if [ "${#files[@]}" -gt 0 ]; then
      # actionlint does not know some 2026 syntax yet; ignore those false errors.
      actionlint \
        -ignore 'unexpected key "(cache-mode|queue|parallel|background|wait|wait-all|cancel)"' \
        -ignore 'label "ubuntu-26\.04(-arm)?" is unknown' \
        -ignore 'specifying action "\$/' \
        "${files[@]}" || failed=1
      ran=1
      echo "Note: a 'step must run script' error on a parallel/wait/cancel step is false (see references/style.md)."
    fi
  fi
else
  echo "SKIP actionlint (install: https://github.com/rhysd/actionlint)"
fi

if command -v zizmor > /dev/null 2>&1; then
  echo "== zizmor"
  zizmor .
  status=$?
  # 1 means zizmor itself failed, for example online audits without access.
  if [ "$status" -eq 1 ]; then
    echo "Retrying without online audits"
    zizmor --offline .
    status=$?
  fi
  [ "$status" -eq 0 ] || failed=1
  ran=1
else
  echo "SKIP zizmor (install: pipx install zizmor)"
fi

if [ -f .github/workflows/actions.lock ]; then
  if command -v gh > /dev/null 2>&1 && gh actions-lock --help > /dev/null 2>&1; then
    echo "== gh actions-lock --verify"
    gh actions-lock --verify || failed=1
    ran=1
    echo "Note: zizmor may report tag refs as unpinned even when actions.lock pins them."
  else
    echo "SKIP lockfile check (install: gh extension install github/gh-actions-lock)"
  fi
fi

if [ "$ran" -eq 0 ]; then
  echo "Nothing was checked" >&2
  exit 2
fi
exit "$failed"

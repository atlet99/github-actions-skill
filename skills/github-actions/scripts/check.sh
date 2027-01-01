#!/usr/bin/env bash
# Check workflows of the repository in the current directory (or in $1).
# Runs whichever tools are installed; changes no files.
#   resolve_action.py   SHA pins match their tags and have no known advisories
#   actionlint          syntax and expressions
#   zizmor              security audit
#   gh actions-lock     lockfile verification (only if actions.lock exists)
# Exit code: 0 clean, 1 findings, 2 no linter could run.
set -uo pipefail

case "${1:-}" in
  -h | --help)
    echo "Usage: check.sh [REPO_DIR]   (default: current directory)"
    echo "Verifies SHA pins, then runs actionlint, zizmor and gh actions-lock --verify, if installed."
    echo "Exit code: 0 clean, 1 findings, 2 no linter could run."
    exit 0
    ;;
esac

scripts="$(cd -- "$(dirname -- "$0")" && pwd)" || exit 2
cd -- "${1:-.}" || exit 2
if [ ! -d .github/workflows ] && [ ! -f action.yml ] && [ ! -f action.yaml ]; then
  echo "No .github/workflows or action.yml here" >&2
  exit 2
fi

ran=0
failed=0

if command -v python3 > /dev/null 2>&1; then
  echo "== pinned actions"
  targets=()
  for target in .github action.yml action.yaml; do
    [ ! -e "$target" ] || targets+=("$target")
  done
  python3 "$scripts/resolve_action.py" --verify "${targets[@]}"
  case $? in
    0) ;; # says nothing about the rest of the workflow, so ran stays 0
    2) echo "WARNING: some pins were not checked, see above" ;;
    *) ran=1 failed=1 ;;
  esac
else
  echo "SKIP pinned actions (needs python3)"
fi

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
        -ignore 'reusable workflow call "\$/' \
        "${files[@]}" || failed=1
      ran=1
      echo "Note: a 'step must run script' error on a parallel/wait/cancel step is false (see references/style.md)."
    fi
  fi
else
  echo "SKIP actionlint (install: https://github.com/rhysd/actionlint/releases/tag/v1.7.12)"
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
  echo "SKIP zizmor (install: pipx install zizmor==1.34.0)"
fi

if [ -f .github/workflows/actions.lock ]; then
  if command -v gh > /dev/null 2>&1 && gh actions-lock --help > /dev/null 2>&1; then
    echo "== gh actions-lock --verify"
    gh actions-lock --verify || failed=1
    ran=1
    echo "Note: zizmor may report tag refs as unpinned even when actions.lock pins them."
  else
    echo "SKIP lockfile check (install: gh extension install github/gh-actions-lock --pin v0.5.1)"
  fi
fi

if [ "$ran" -eq 0 ]; then
  echo "No linter is installed: the workflows themselves were not checked" >&2
  exit 2
fi
exit "$failed"

#!/usr/bin/env bash
# Run before git push: apply auto-fixing pre-commit hooks, commit fixes, then verify.
set -euo pipefail

ROOT="$(git rev-parse --show-toplevel)"
cd "$ROOT"

precommit() {
  if command -v uv >/dev/null 2>&1 && uv tool run pre-commit --version >/dev/null 2>&1; then
    uv tool run pre-commit "$@"
  elif command -v pre-commit >/dev/null 2>&1; then
    pre-commit "$@"
  else
    echo "pre-push: pre-commit not found (run: make precommit-install)" >&2
    exit 1
  fi
}

AUTOFIX_HOOKS=(
  trailing-whitespace
  end-of-file-fixer
  mixed-line-ending
)

# Apply fixes (one hook id per invocation; pre-commit run accepts a single hook).
for hook in "${AUTOFIX_HOOKS[@]}"; do
  precommit run --all-files "$hook" || true
done

if git diff --quiet && git diff --cached --quiet; then
  precommit run --all-files
  exit 0
fi

git add -u

if ! git diff --cached --quiet; then
  if git rev-parse --verify "@{upstream}" >/dev/null 2>&1; then
    ahead="$(git rev-list --count "@{upstream}..HEAD")"
  else
    ahead="$(git rev-list --count HEAD)"
  fi

  if [ "${ahead}" -ge 1 ]; then
    if [ "${ahead}" -eq 1 ]; then
      git commit --amend --no-edit --no-verify
    else
      git commit -m "chore: apply formatting fixes before push" --no-verify
    fi
  else
    echo "pre-push: fixes are staged but you have no unpushed commits." >&2
    echo "pre-push: run 'git commit' for your changes, then push again." >&2
    exit 1
  fi
fi

precommit run --all-files

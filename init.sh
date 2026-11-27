#!/usr/bin/env bash
# autocoder-harness project bootstrap.
#
# Creates the control-file skeleton and the label vocabulary for one project.
# Run once, from the repository root, at the end of a project-birth planning
# conversation. Idempotent: existing files are never overwritten, existing labels
# are never modified. Fails closed — every precondition is checked before
# anything is written.
#
# Usage:  bash init.sh [--dry-run]

set -euo pipefail

DRY_RUN=0
[[ "${1:-}" == "--dry-run" ]] && DRY_RUN=1

say()  { printf '  %s\n' "$*"; }
ok()   { printf '  \033[32m✓\033[0m %s\n' "$*"; }
warn() { printf '  \033[33m!\033[0m %s\n' "$*"; }
die()  { printf '\033[31m✗ %s\033[0m\n' "$*" >&2; exit 1; }

run() {
  if (( DRY_RUN )); then
    say "would run: $*"
  else
    "$@"
  fi
}

write_file() {
  if (( DRY_RUN )); then
    say "would write: $1"
  else
    cat > "$1"
  fi
}

printf '\nautocoder-harness init\n\n'

# ----------------------------------------------------------- preconditions

command -v git >/dev/null 2>&1 || die "git not found on PATH."
command -v gh  >/dev/null 2>&1 || die "gh not found on PATH. Install the GitHub CLI, then re-run."

git rev-parse --git-dir >/dev/null 2>&1 || die "not inside a git repository. Run 'git init' first."

ROOT="$(git rev-parse --show-toplevel)"
[[ "$PWD" == "$ROOT" ]] || die "run this from the repository root: $ROOT"

gh auth status >/dev/null 2>&1 || die "gh is not authenticated. Run 'gh auth login', then re-run."

gh repo view --json nameWithOwner >/dev/null 2>&1 \
  || die "no GitHub repository for this checkout. Run 'gh repo create --source=. --private --push', then re-run."

REPO="$(gh repo view --json nameWithOwner -q .nameWithOwner)"
ok "repository: $REPO"

if [[ -d .autocoder ]]; then
  warn ".autocoder/ already exists — existing files will be left untouched."
fi

# --------------------------------------------------------------- structure

for dir in .autocoder .autocoder/state docs docs/decisions; do
  if [[ -d "$dir" ]]; then
    say "exists: $dir/"
  else
    run mkdir -p "$dir"
    ok "created: $dir/"
  fi
done

if [[ -f .autocoder/config.yml ]]; then
  say "exists: .autocoder/config.yml (left as is)"
else
  warn "no .autocoder/config.yml — copy it from the plugin's templates/config.yml"
  warn "and set commands.test, or the Stop test gate stays inactive."
fi

# .autocoder/state/ holds runtime markers and supervisor state: machine-written,
# never useful in a diff, and a stale marker in git would look like a held lock.
if [[ -f .autocoder/.gitignore ]]; then
  say "exists: .autocoder/.gitignore"
else
  run bash -c 'printf "state/\nworkspaces/\nlogs/\nrun.log\nrun.pid\n" > .autocoder/.gitignore'
  ok "created: .autocoder/.gitignore"
fi

for doc in docs/SPEC.md docs/SCOPE.md docs/PLAN.md docs/SYNOPSIS.md docs/contracts.md docs/fitness.md; do
  if [[ -f "$doc" ]]; then
    say "exists: $doc"
  else
    warn "missing: $doc — the planning conversation writes this"
  fi
done

# .claude/settings.json pre-approves the gh and git commands the harness's own
# interactive commands run, so a turn after a command's first does not ask before
# each one. Narrow rules only: a broad rule is dropped in auto mode and would
# silently do nothing. A rule is a prefix, so `git push -u origin feature/*`
# also matches a trailing flag or refspec; the commands never add one. `gh api`
# — the assignee lock — is left out: it reaches every endpoint. Never
# overwritten — a project's rules are its own (D-026).
# The planning conversation appends the project's commands.test/lint/smoke.
if [[ -f .claude/settings.json ]]; then
  say "exists: .claude/settings.json (left as is)"
else
  run mkdir -p .claude
  write_file .claude/settings.json <<'EOF'
{
  "permissions": {
    "allow": [
      "Bash(gh auth status:*)",
      "Bash(gh repo view:*)",
      "Bash(gh issue view:*)",
      "Bash(gh issue list:*)",
      "Bash(gh issue edit:*)",
      "Bash(gh issue comment:*)",
      "Bash(gh issue create:*)",
      "Bash(gh pr view:*)",
      "Bash(gh pr list:*)",
      "Bash(gh pr create:*)",
      "Bash(gh pr checks:*)",
      "Bash(gh label list:*)",
      "Bash(gh label create:*)",
      "Bash(git status:*)",
      "Bash(git rev-parse:*)",
      "Bash(git diff:*)",
      "Bash(git log:*)",
      "Bash(git branch --show-current)",
      "Bash(git branch -r --list:*)",
      "Bash(git symbolic-ref:*)",
      "Bash(git config user.name)",
      "Bash(git config user.email)",
      "Bash(git fetch:*)",
      "Bash(git add:*)",
      "Bash(git commit:*)",
      "Bash(git merge:*)",
      "Bash(git checkout -B feature/*)",
      "Bash(gh run list:*)",
      "Bash(gh run view:*)",
      "Bash(git push)",
      "Bash(git push -u origin feature/*)",
      "Bash(git push origin feature/*)"
    ]
  }
}
EOF
  ok "created: .claude/settings.json (narrow allow rules for gh and git)"
fi

# ------------------------------------------------------------------ labels
# The taxonomy is deliberately tiny; these are the only labels the harness reads
# or writes. blocked-by:E-<issue>-<n> labels are created on demand by the supervisor.

create_label() {
  local name="$1" color="$2" desc="$3"
  if gh label list --limit 200 --json name -q '.[].name' | grep -Fxq "$name"; then
    say "label exists: $name"
  else
    run gh label create "$name" --color "$color" --description "$desc"
    ok "label created: $name"
  fi
}

create_label autocoder      "5319e7" "Harness-managed feature"
create_label backlog        "cfd3d7" "Not yet workable; never scheduled"
create_label in-progress    "0e8a16" "A session holds the lock"
create_label needs-human    "d93f0b" "Open escalation; never scheduled"
create_label auto-merge-ok  "1d76db" "Feature class has earned merge autonomy"
create_label design-debt    "fbca04" "Design work; schedulable once planning stamps it"

# ------------------------------------------------------------------- report

printf '\n'
if (( DRY_RUN )); then
  printf 'Dry run: nothing was written.\n\n'
  exit 0
fi

MISSING=0
for doc in docs/SPEC.md docs/PLAN.md docs/SYNOPSIS.md docs/contracts.md docs/fitness.md .autocoder/config.yml; do
  [[ -f "$doc" ]] || MISSING=1
done

if (( MISSING )); then
  printf 'Initialized, incomplete.\n'
  printf 'Finish the planning conversation so the control documents exist, then\n'
  printf 'run /autocoder-harness:doctor to confirm the project is ready.\n\n'
else
  printf 'Initialized.\n'
  printf 'Next: /autocoder-harness:doctor, then /autocoder-harness:work #N\n\n'
fi

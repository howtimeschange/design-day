#!/usr/bin/env bash
set -euo pipefail

ROOT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
cd "$ROOT_DIR"

python3 scripts/validate-skill.py
bash scripts/lint-agents.sh
python3 scripts/design_day.py roles >/dev/null

if [[ -f "$HOME/.codex/skills/.system/skill-creator/scripts/quick_validate.py" ]]; then
  python3 "$HOME/.codex/skills/.system/skill-creator/scripts/quick_validate.py" "$ROOT_DIR"
fi

echo "All design-day skill checks passed."

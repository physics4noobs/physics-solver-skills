#!/usr/bin/env bash
# Build .skill files for all three solvers. Requires anthropics/skills installed
# so the packaging script is available.
#
# Usage:
#   ./build.sh [output-dir]
#
# Output goes to ./dist/ by default.

set -euo pipefail

OUT="${1:-./dist}"
mkdir -p "$OUT"

# Prefer the local skill-creator if present; fall back to installing from pip
if [ -d "$HOME/.claude/skills/skill-creator/scripts" ]; then
  SKILL_CREATOR="$HOME/.claude/skills/skill-creator"
elif command -v skill-creator &> /dev/null; then
  SKILL_CREATOR=""
else
  echo "skill-creator not found. Clone anthropics/skills to ~/.claude/skills/ first."
  echo "  git clone https://github.com/anthropics/skills ~/.claude/skills/"
  exit 1
fi

for skill in jee-main-physics-solver jee-advanced-physics-solver neet-physics-solver; do
  echo "=== Packaging $skill ==="
  if [ -n "$SKILL_CREATOR" ]; then
    (cd "$SKILL_CREATOR" && python3 -m scripts.package_skill "$(pwd -P)/../../$skill" "$OUT")
  fi
done

echo ""
echo "Built skills:"
ls -la "$OUT"/*.skill

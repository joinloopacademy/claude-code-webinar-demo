#!/usr/bin/env bash
# hooks/pre_tool_lint.sh
# Claude Code PreToolUse hook — runs before any bash command
# Blocks execution if ruff finds Python lint errors
#
# Register in settings.json:
# {
#   "hooks": {
#     "PreToolUse": [{ "matcher": "Bash", "hooks": [{ "type": "command", "command": "bash hooks/pre_tool_lint.sh" }] }]
#   }
# }

set -euo pipefail

TOOL_NAME="${CLAUDE_TOOL_NAME:-}"
TOOL_INPUT="${CLAUDE_TOOL_INPUT:-}"

# Only lint-check when Claude is about to run Python-related bash commands
if [[ "$TOOL_NAME" != "Bash" ]]; then
  exit 0
fi

# Run ruff on src/ — exit non-zero blocks the tool call
if command -v ruff &>/dev/null; then
  echo "🔍 [PreToolUse] Running ruff lint check..."
  if ! ruff check src/ --quiet; then
    echo "❌ Ruff found lint errors. Fix them before proceeding."
    echo "   Run: ruff check src/ to see details"
    echo "   Run: ruff check src/ --fix to auto-fix"
    exit 1
  fi
  echo "✅ Lint check passed"
fi

exit 0

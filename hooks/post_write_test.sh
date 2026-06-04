#!/usr/bin/env bash
# hooks/post_write_test.sh
# Claude Code PostToolUse hook — runs after any file write
# Auto-triggers pytest when a .py file is written
#
# Register in settings.json:
# {
#   "hooks": {
#     "PostToolUse": [{ "matcher": "Write|Edit|MultiEdit", "hooks": [{ "type": "command", "command": "bash hooks/post_write_test.sh" }] }]
#   }
# }

set -euo pipefail

TOOL_OUTPUT="${CLAUDE_TOOL_OUTPUT:-}"
FILE_PATH="${CLAUDE_FILE_PATH:-}"

# Only trigger for Python files
if [[ "$FILE_PATH" != *.py ]]; then
  exit 0
fi

# Skip test files themselves to avoid infinite loops
if [[ "$FILE_PATH" == *tests* ]]; then
  exit 0
fi

echo ""
echo "🧪 [PostToolUse] Python file changed: $FILE_PATH"
echo "    Auto-running related tests..."
echo ""

if command -v pytest &>/dev/null; then
  # Run tests with short output — don't fail the hook on test failures
  # (Claude will see the output and decide what to do)
  pytest src/tests/ -v --tb=short -q 2>&1 || true
  echo ""
fi

exit 0

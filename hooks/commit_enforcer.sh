#!/usr/bin/env bash
# hooks/commit_enforcer.sh
# Claude Code PreToolUse hook — validates commit message format before git commit
# Enforces conventional commits: type(scope): description
#
# Triggered when Claude uses Bash with 'git commit' in the command

set -euo pipefail

TOOL_NAME="${CLAUDE_TOOL_NAME:-}"
TOOL_INPUT="${CLAUDE_TOOL_INPUT:-}"

# Only trigger on git commit commands
if [[ "$TOOL_NAME" != "Bash" ]] || [[ "$TOOL_INPUT" != *"git commit"* ]]; then
  exit 0
fi

# Extract commit message from the command
COMMIT_MSG=$(echo "$TOOL_INPUT" | grep -oP '(?<=-m ")[^"]+' || echo "")

if [[ -z "$COMMIT_MSG" ]]; then
  exit 0  # Can't extract — let it proceed
fi

echo "📝 [PreToolUse] Validating commit message format..."
echo "   Message: \"$COMMIT_MSG\""

# Conventional commit pattern: type(scope): description
PATTERN="^(feat|fix|refactor|test|docs|chore|perf|ci|build|revert)(\([a-z0-9-]+\))?: .{10,}"

if echo "$COMMIT_MSG" | grep -qP "$PATTERN"; then
  echo "✅ Commit message follows conventional commit format"
  exit 0
else
  echo ""
  echo "❌ Commit message does not follow conventional commit format."
  echo ""
  echo "   Required format: type(scope): description (min 10 chars)"
  echo "   Valid types: feat | fix | refactor | test | docs | chore | perf"
  echo ""
  echo "   Examples:"
  echo "   ✓ feat(api): add user registration endpoint"
  echo "   ✓ fix(utils): handle division by zero in calculate_discount"
  echo "   ✗ fixed stuff"
  echo "   ✗ WIP"
  echo ""
  exit 1
fi

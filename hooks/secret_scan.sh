#!/usr/bin/env bash
# hooks/secret_scan.sh
# Claude Code PreToolUse hook — scans for hardcoded secrets before any bash run
# Catches API keys, passwords, tokens accidentally added to source files
#
# Register in settings.json alongside pre_tool_lint.sh

set -euo pipefail

TOOL_NAME="${CLAUDE_TOOL_NAME:-}"

if [[ "$TOOL_NAME" != "Bash" ]]; then
  exit 0
fi

echo "🔐 [PreToolUse] Scanning for hardcoded secrets..."

# Patterns to flag
SECRET_PATTERNS=(
  "password\s*=\s*['\"][^'\"]{4,}"
  "api_key\s*=\s*['\"][^'\"]{8,}"
  "secret\s*=\s*['\"][^'\"]{8,}"
  "token\s*=\s*['\"][^'\"]{8,}"
  "AWS_ACCESS_KEY_ID\s*=\s*['\"][^'\"]+"
  "sk-[a-zA-Z0-9]{32,}"
)

FOUND=0

for pattern in "${SECRET_PATTERNS[@]}"; do
  matches=$(grep -rniE "$pattern" src/ --include="*.py" 2>/dev/null || true)
  if [[ -n "$matches" ]]; then
    echo "⚠️  Potential secret found:"
    echo "$matches"
    FOUND=1
  fi
done

if [[ $FOUND -eq 1 ]]; then
  echo ""
  echo "❌ Secret scan flagged potential hardcoded credentials."
  echo "   Review the above lines before proceeding."
  echo "   Use environment variables instead: os.getenv('MY_SECRET')"
  exit 1
fi

echo "✅ No hardcoded secrets detected"
exit 0

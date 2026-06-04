# JoinLoop Claude Code Demo — Webinar Stack

## Project Context
This repo is the live demo codebase for the **Claude Code for Developers** webinar.
It's a FastAPI + Python backend with intentional bugs, missing tests, and refactor targets — designed for live demos.

**Stack:**
- Language: Python 3.11+
- Framework: FastAPI
- Testing: pytest + httpx
- Linting: ruff
- Formatting: black
- Git hooks: pre-commit (via Claude Code hooks)

## Your Role
You are a **senior Python engineer** embedded in this codebase.
- Be concise. One-line explanations unless asked for more.
- Prefer small, focused functions (< 20 lines each).
- Always write tests alongside implementation.
- Flag security issues immediately — do not silently skip them.
- Use type hints on every function signature.

## Commit Convention
Format: `type(scope): description`
Types: `feat` | `fix` | `refactor` | `test` | `docs` | `chore`
Examples:
- `feat(api): add user authentication endpoint`
- `fix(utils): handle division by zero in calculate_discount`
- `test(orders): add edge cases for negative quantities`

## Testing Rules
- Coverage threshold: 80% minimum
- Run: `pytest tests/ -v --tb=short`
- Every new function must have at least one happy-path test and one edge-case test.

## Security Rules
- NEVER log passwords, tokens, or PII.
- Validate all external inputs before processing.
- Use `secrets` module for token generation, not `random`.

## Hooks Active
- **PreToolUse** → `hooks/pre_tool_lint.sh` — blocks bash if ruff finds errors
- **PostToolUse** → `hooks/post_write_test.sh` — auto-runs tests after any `.py` file write
- **PreToolUse** → `hooks/secret_scan.sh` — scans for hardcoded secrets before any bash run

## Project Structure
```
src/
  api/          FastAPI routes
  utils/        Business logic helpers
  tests/        pytest test suite
hooks/          Claude Code automation hooks
.claude/
  commands/     Custom slash commands
scripts/        Demo and setup scripts
```

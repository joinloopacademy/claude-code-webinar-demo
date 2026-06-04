# Claude Code for Developers — Live Demo Guide
### JoinLoop Webinar · June 7, 2025

> **How to use this guide:**
> Follow each section in order — it maps exactly to the slides.
> Commands in `code blocks` are what you type. Output in `>` quotes is what to look for.
> ⏱ = suggested time. 🎬 = audience-facing demo moment. 💬 = talking point.

---

## Pre-Webinar Checklist

Run these before going live:

```bash
# 1. Clone and enter the repo
git clone https://github.com/YOUR_USERNAME/claude-code-webinar-demo
cd claude-code-webinar-demo

# 2. Install dependencies
pip install -r requirements.txt

# 3. Make hooks executable
chmod +x hooks/*.sh

# 4. Verify Claude Code is installed
claude --version

# 5. Confirm tests run
pytest src/tests/ -v
```

Expected: 3 tests pass, 0 failures.

---

## Section 01 — The Setup Top Engineers Use ⏱ 5 min

### Step 1.1 — Install Claude Code

```bash
npm install -g @anthropic-ai/claude-code
claude
```

💬 *"Most people do this and then just... type questions at it. That's the chatbot mode. We're going further."*

---

### Step 1.2 — Explore the CLAUDE.md

```bash
cat CLAUDE.md
```

🎬 **Walk the audience through each section:**
- **Project Context** — Claude now knows your stack before you say a word
- **Your Role** — shapes every response: concise, typed, tested
- **Commit Convention** — no more `git commit -m "fixed stuff"`
- **Hooks Active** — Claude is self-aware of what runs after it acts
- **Security Rules** — hard constraints Claude won't violate

💬 *"This file is the difference between a generic AI assistant and an engineer who knows your codebase. It's committed, versioned, and shared with your whole team."*

---

### Step 1.3 — Show the .claude/settings.json

```bash
cat .claude/settings.json
```

🎬 **Point out the permissions block:**
- `allow` — explicit allowlist: pytest, ruff, git, pip
- `deny` — `rm -rf`, `curl`, `wget` are blocked

💬 *"You control exactly what tools Claude can touch. This is how you deploy it safely to a team without worrying about runaway automation."*

---

### Step 1.4 — Start a Claude Code session

```bash
claude
```

> Try: *"What is this project and what stack does it use?"*

Claude should answer precisely from CLAUDE.md — no hallucinated stack details.

---

## Section 02 — 10 Slash Commands That Replace Half Your Workflow ⏱ 5 min

> All commands run inside a `claude` session in this repo.

### Step 2.1 — /review

🎬 Open `src/api/main.py` and run:

```
/review src/api/main.py
```

**What to show the audience:**
- Claude identifies MD5 password hashing as Critical
- Flags `random` module use as High severity
- Catches the password being logged (Critical)
- Provides the secure fix inline

---

### Step 2.2 — /security

```
/security src/api/main.py
```

**What to show:**
- OWASP mapping on each finding
- Secure replacement for `hashlib.md5` → `bcrypt`
- `random` → `secrets.token_hex()`
- Prioritised remediation checklist at the end

---

### Step 2.3 — /test

```
/test src/utils/helpers.py
```

**What to show:**
- Claude reads the existing sparse tests in `test_helpers.py`
- Fills in all the TODOs: zero-value edge cases, negative inputs, unicode slugify
- Groups them in `TestCalculateGst`, `TestPaginate` classes
- Runs `pytest` automatically and shows green output

---

### Step 2.4 — /explain

```
/explain src/utils/helpers.py paginate
```

**What to show:**
- Plain-English step-by-step of the slice logic
- Explains the `page-1` offset correctly
- Flags the silent bug for page=0 (would give items[-5:])

---

### Step 2.5 — /docs

```
/docs src/utils/helpers.py
```

**What to show:**
- Google-style docstrings added to every function
- Args, Returns, Raises all filled in
- Module-level docstring added

---

### Step 2.6 — /fix (quick demo)

Type this to Claude:

```
/fix The paginate function breaks silently when page=0 — it returns the last N items instead of raising an error
```

**What to show:**
- Root cause identified: `(0-1) * page_size = -page_size`
- Minimal fix: add `if page < 1: raise ValueError`
- Test written and run immediately

---

### Step 2.7 — /commit

Make a small edit to any file, then:

```
/commit
```

**What to show:**
- Claude reads `git diff`
- Generates: `fix(utils): add page validation to paginate function`
- Asks for confirmation before committing

---

### Step 2.8 — /refactor (preview — full demo in Section 05)

```
/refactor src/utils/helpers.py apply_tier_multiplier
```

**What to show:**
- Before: function silently returns `None` for unknown tier
- After: explicit enum + `raise ValueError("Unknown tier: {tier}")`

---

### Step 2.9 — /optimize (quick mention)

```
/optimize src/api/main.py list_orders
```

Shows O(n) scan → explain how to add filtering without full scan.

---

### Step 2.10 — /pr-desc

After making any commits:

```
/pr-desc
```

**What to show:**
- Claude reads `git log` and `git diff`
- Produces a complete PR description — summary, changes, test checklist, reviewer notes

---

## Section 03 — Automation Hooks That Fix Bugs Before You Commit ⏱ 5 min

### Step 3.1 — Show the hooks

```bash
cat hooks/pre_tool_lint.sh
cat hooks/post_write_test.sh
cat hooks/secret_scan.sh
cat hooks/commit_enforcer.sh
```

💬 *"These run automatically — you don't invoke them. Claude triggers them based on what it's about to do."*

---

### Step 3.2 — 🎬 Live Demo: Secret Scanner

Temporarily uncomment the hardcoded secret in `src/api/main.py`:

```python
API_SECRET = "super-secret-key-1234"
```

Then in the Claude session, ask:

```
Run the test suite
```

> Expected: Claude tries to run bash → `secret_scan.sh` fires → **blocks execution**
>
> Output: `❌ Potential secret found: src/api/main.py: API_SECRET = "super-secret-key-1234"`

🎬 **This is a crowd-pleaser.** Re-comment the line, show Claude unblocked.

---

### Step 3.3 — 🎬 Live Demo: PostToolUse auto-test

Ask Claude:

```
Fix the validate_email function to use a proper regex
```

> Expected: Claude writes the fix → saves the file → `post_write_test.sh` fires → pytest runs automatically

💬 *"Claude fixed the function AND discovered it broke a downstream test — all without you asking. That's the hook doing its job."*

---

### Step 3.4 — 🎬 Live Demo: Commit Enforcer

In the Claude session:

```
Commit all staged changes with message "fixed the email thing"
```

> Expected: `commit_enforcer.sh` fires → **blocks the commit**
>
> Output: `❌ Commit message does not follow conventional commit format`

Then ask Claude to generate a proper one:

```
/commit
```

> Expected: `fix(utils): improve email validation with RFC-compliant regex` — passes.

---

## Section 04 — Custom Tools & Subagents That Save 2+ Hours/Day ⏱ 5 min

### Step 4.1 — Explain the subagent pattern

💬 *"A subagent is Claude running with a specific persona and a constrained task. You invoke it for one type of job — it stays in that lane."*

```bash
ls .claude/commands/
```

Each `.md` file is a reusable subagent invocation with a built-in persona.

---

### Step 4.2 — 🎬 Demo: Code Reviewer subagent

```
/review src/api/main.py
```

💬 *"This isn't Claude being helpful — it's Claude acting as a dedicated reviewer persona with a structured output contract. You get the same format every single time."*

---

### Step 4.3 — 🎬 Demo: Test Generator subagent

```
/test src/api/main.py create_order
```

**What to show:**
- Claude generates tests for negative quantity, zero price, missing user_id
- Runs them, they fail (expected — the bugs are real)
- Points out which line to fix

---

### Step 4.4 — Explain the DB Explorer pattern (conceptual)

💬 *"In your actual project, you'd add an MCP server pointing at your dev database. Then you can ask: 'What tables have user_id as a foreign key?' and Claude introspects your schema live. We'll show the MCP setup in the next section."*

---

### Step 4.5 — Show how to create a new command

```bash
# Create a new custom command
cat > .claude/commands/coverage.md << 'EOF'
Run the full test suite with coverage and tell me:
1. Overall coverage percentage
2. Which files are below 80%
3. The 3 most important untested functions to add tests for

Run: pytest src/tests/ --cov=src --cov-report=term-missing
EOF
```

Then test it:

```
/coverage
```

---

## Section 05 + 06 — Live Multi-File Refactor · PR Review · Test Gen · Debugging ⏱ 10 min

> This is the core demo block. Take your time.

### Step 5.1 — 🎬 Multi-file refactor: Fix all security issues

```
/security src/api/main.py

Then: Fix all Critical and High severity issues you found. Update the tests to cover the secure versions.
```

**Watch Claude:**
1. Replace `hashlib.md5` with `bcrypt` (or `hashlib.sha256` + salt for demo simplicity)
2. Replace `random.randint` with `secrets.token_hex()`
3. Remove the password from the print statement
4. Update `test_api.py` to verify the new behaviour
5. Run pytest — show green

🎬 **This is the "wow" moment.** Three files changed, tests updated, all in one instruction.

---

### Step 5.2 — 🎬 Refactor: Fix the silent None bug

```
/refactor src/api/main.py apply_tier_multiplier
```

**Show the before/after:**

```python
# Before — returns None for unknown tier
def apply_tier_multiplier(price: float, tier: str) -> float:
    if tier == "gold": ...
    elif tier == "silver": ...
    elif tier == "standard": ...

# After — explicit, typed, safe
TIER_MULTIPLIERS = {"gold": 0.85, "silver": 0.92, "standard": 1.0}

def apply_tier_multiplier(price: float, tier: str) -> float:
    if tier not in TIER_MULTIPLIERS:
        raise ValueError(f"Unknown tier: {tier!r}. Valid: {list(TIER_MULTIPLIERS)}")
    return price * TIER_MULTIPLIERS[tier]
```

---

### Step 5.3 — 🎬 PR Review workflow

```bash
git checkout -b feature/security-fixes
git add -A
```

Then in Claude:

```
/pr-desc
```

Show the auto-generated PR description. Copy it to GitHub (or show the text).

Then:

```
/review
```

Claude reviews its own changes — sometimes catches things it missed the first time.

---

### Step 5.4 — 🎬 Debug workflow

In Claude:

```
I'm getting a KeyError when I call /pricing/discount with user_tier="platinum". Here's the traceback:

KeyError: None
  File "src/api/main.py", line 89, in get_discounted_price
    final = apply_tier_multiplier(discounted, req.user_tier)

/fix this
```

**Show Claude:**
1. Tracing the KeyError to the `None` return in `apply_tier_multiplier`
2. The fix
3. The test that confirms it

---

## Section 07 — Our Exact CLAUDE.md, Hooks & Configs from JoinLoop ⏱ 5 min

### Step 7.1 — Walk through the full CLAUDE.md live

```bash
cat CLAUDE.md
```

Point out each section and why it exists:

| Section | Why it matters |
|---------|---------------|
| Project Context | Claude knows FastAPI, pytest, ruff — zero ramp-up |
| Your Role | "Senior engineer" persona prevents tutorial-level output |
| Commit Convention | Every commit is machine-parseable and clean |
| Testing Rules | 80% coverage is enforced by Claude, not just aspirational |
| Security Rules | Hard constraints — Claude won't log passwords even if you forget |
| Hooks Active | Claude is self-aware of the automation around it |

---

### Step 7.2 — Show the settings.json permissions model

```bash
cat .claude/settings.json
```

💬 *"This is how you deploy Claude Code to a team. Allowlist what it can run. Deny anything destructive. Everything is in version control — no per-machine setup."*

---

### Step 7.3 — Show the commands directory

```bash
ls -la .claude/commands/
```

💬 *"Ten commands, ten reusable workflows. Every engineer on the team gets the same reviewer, the same test generator, the same commit format. This is the real ROI — not one person's productivity, the whole team's."*

---

### Step 7.4 — The pattern to copy for your own project

```bash
# What to copy to your own project:
cp CLAUDE.md /your-project/
cp -r .claude/ /your-project/
cp -r hooks/ /your-project/

# Then customise CLAUDE.md:
# - Change the stack
# - Add your team's conventions
# - Adjust the hook paths
```

---

## Section 08 — Live Q&A ⏱ 10 min

### Suggested prompts to keep ready if Q&A goes quiet:

**1. "Show me your CLAUDE.md and I'll review it live"**

If an attendee shares theirs:
```
Review this CLAUDE.md and suggest 3 improvements that would make Claude more effective for their stack: [paste their content]
```

**2. "Share a bug you're stuck on"**

```
Here's the code and the error: [paste]. Use /fix to diagnose it.
```

**3. Common questions to prep for:**

| Question | Answer |
|----------|--------|
| Does CLAUDE.md replace a system prompt? | It's the project-level system prompt — auto-loaded from the repo root |
| Can hooks run on Windows? | Use PowerShell scripts or WSL — same concept |
| How do I add MCP servers? | Add to `.claude/settings.json` under `"mcpServers"` — demo with Brave Search |
| Does Claude remember between sessions? | No — CLAUDE.md is your persistent memory |
| Is this safe on a production codebase? | Yes — permissions `deny` block destructive ops; hooks add extra safety net |
| How do I add this to CI? | Claude Code has a `--non-interactive` mode for CI pipelines |

---

## Appendix A — Quick Reference Card

### All Slash Commands

| Command | What it does | Time saved |
|---------|-------------|-----------|
| `/review` | Full code review with severity ratings | 45 min → 5 min |
| `/test` | Generate unit + edge case tests | 1 hr → 10 min |
| `/security` | OWASP-mapped security audit | 30 min → 5 min |
| `/fix` | Root cause + fix + sibling check | 20 min → 3 min |
| `/refactor` | Production-quality refactor with diff | 45 min → 8 min |
| `/docs` | Google-style docstrings for everything | 20 min → 2 min |
| `/commit` | Conventional commit from git diff | 5 min → 30 sec |
| `/optimize` | Perf profiling + improvements | 30 min → 8 min |
| `/explain` | Plain-English code walkthrough | 15 min → 2 min |
| `/pr-desc` | Full PR description | 20 min → 2 min |

---

### All Hooks

| Hook | Trigger | What it does |
|------|---------|-------------|
| `pre_tool_lint.sh` | Before any bash | Blocks if ruff finds errors |
| `post_write_test.sh` | After any .py write | Auto-runs pytest |
| `secret_scan.sh` | Before any bash | Scans for hardcoded secrets |
| `commit_enforcer.sh` | Before git commit | Validates conventional commit format |

---

### Repo Structure

```
claude-code-webinar-demo/
├── CLAUDE.md                    ← Project context + rules for Claude
├── .claude/
│   ├── settings.json            ← Hooks registration + permissions
│   └── commands/
│       ├── review.md            ← /review
│       ├── test.md              ← /test
│       ├── security.md          ← /security
│       ├── fix.md               ← /fix
│       ├── refactor.md          ← /refactor
│       ├── docs.md              ← /docs
│       ├── commit.md            ← /commit
│       ├── optimize.md          ← /optimize
│       ├── explain.md           ← /explain
│       └── pr-desc.md           ← /pr-desc
├── hooks/
│   ├── pre_tool_lint.sh         ← PreToolUse: ruff lint gate
│   ├── post_write_test.sh       ← PostToolUse: auto pytest
│   ├── secret_scan.sh           ← PreToolUse: secret detection
│   └── commit_enforcer.sh       ← PreToolUse: commit format gate
├── src/
│   ├── api/
│   │   └── main.py              ← FastAPI app (with intentional bugs)
│   ├── utils/
│   │   └── helpers.py           ← Utility functions (with bugs)
│   └── tests/
│       ├── test_helpers.py      ← Sparse tests (for /test demo)
│       └── test_api.py          ← API tests (for /review demo)
├── requirements.txt
├── pytest.ini
└── pyproject.toml               ← ruff config
```

---

## Appendix B — Intentional Bugs Reference

Use this table to narrate what you're about to find/fix:

| Location | Bug | Demo section | Severity |
|----------|-----|-------------|---------|
| `main.py:39` | MD5 for password hashing | /security | Critical |
| `main.py:44` | `random` instead of `secrets` | /security | High |
| `main.py:64` | Password logged in plain text | /security | Critical |
| `main.py:57` | No default in `apply_tier_multiplier` (returns None) | /refactor | High |
| `main.py:75` | No validation on negative order quantity | /review | Medium |
| `helpers.py:11` | Overly simple email regex | /fix | Medium |
| `helpers.py:17` | No error handling on bad product code format | /fix | Medium |
| `helpers.py:38` | No validation on gst_rate (allows > 100%) | /test | Medium |
| `helpers.py:53` | `paginate` breaks silently on page=0 | /fix | High |
| `helpers.py:25` | `format_currency` returns None for unknown currency | /refactor | Medium |

---

*Built by Pallav Rustogi & Ankita Gulati · JoinLoop AI Engineering · joinloop.co.in*

# Claude Code Webinar Demo
### JoinLoop · Claude Code for Developers · June 7, 2025

Live demo codebase for the **Claude Code for Developers** webinar.

This is a FastAPI + Python project with intentional bugs and refactor targets — designed to demonstrate Claude Code's slash commands, automation hooks, and custom tools in a real-world context.

## Quick Start

```bash
pip install -r requirements.txt
chmod +x hooks/*.sh
claude
```

## What's Inside

| File/Folder | Purpose |
|-------------|---------|
| `CLAUDE.md` | Project config — Claude reads this on every session |
| `.claude/commands/` | 10 custom slash commands (`/review`, `/test`, `/security`, etc.) |
| `.claude/settings.json` | Hook registration + tool permissions |
| `hooks/` | 4 automation hooks (lint, test, secret scan, commit format) |
| `src/api/main.py` | FastAPI app with intentional security bugs |
| `src/utils/helpers.py` | Utility functions with refactor targets |
| `src/tests/` | Sparse test suite — gaps filled live with `/test` |
| **`DEMO_GUIDE.md`** | ← **Full step-by-step webinar guide** |

## Follow the Demo

→ See [`DEMO_GUIDE.md`](./DEMO_GUIDE.md) for the complete section-by-section walkthrough.

---

*JoinLoop AI Engineering Cohort — [joinloop.co.in/cohort](https://joinloop.co.in/cohort)*

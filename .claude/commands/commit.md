Generate a conventional commit message for the current staged changes.

Steps:
1. Run `git diff --staged` to see what's staged
2. If nothing staged, run `git diff HEAD` for unstaged changes
3. Analyse the changes and write a commit message following this format:

```
type(scope): short description (max 72 chars)

- Bullet point detail 1
- Bullet point detail 2 (if needed)
```

Valid types: feat | fix | refactor | test | docs | chore | perf
Scope: the module or component changed (api, utils, tests, hooks, config)

Then ask: "Stage all changes and commit with this message? (y/n)"
If yes, run `git add -A && git commit -m "..."`.

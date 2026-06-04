Generate a complete pull request description for the current branch changes.

Run `git log main..HEAD --oneline` and `git diff main...HEAD` to understand the changes.

Output the PR description in this format:

## Summary
[2-3 sentence overview of what this PR does and why]

## Changes
- **Type** (feat/fix/refactor): Description of change

## Testing
- [ ] Unit tests added/updated
- [ ] Integration tests pass
- [ ] Manual testing steps (list them)

## Screenshots / Demo
[Note if applicable — e.g. "API response shown in test output"]

## Notes for Reviewer
[Anything the reviewer should pay special attention to]

---
Keep it factual. No filler. A reviewer should understand the full scope in 60 seconds.

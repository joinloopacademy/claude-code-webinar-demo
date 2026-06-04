Review the current git diff or the file I specify.

For each issue found, output:
- **Severity**: Critical / High / Medium / Low
- **Location**: file:line
- **Issue**: What's wrong
- **Fix**: Concrete code suggestion

Finish with a **Summary** section: total issues by severity, and an overall recommendation (Approve / Request Changes / Needs Major Work).

If no file is specified, review the output of `git diff HEAD`.

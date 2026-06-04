Perform a security audit on the file or function I specify.

Check for:
- **Injection vulnerabilities** (SQL, command, path traversal)
- **Insecure cryptography** (MD5/SHA1 for passwords, weak random, hardcoded secrets)
- **Input validation gaps** (missing bounds checks, unvalidated user input)
- **Information leakage** (passwords/tokens in logs, verbose error messages)
- **Authentication issues** (missing auth checks, insecure token generation)
- **OWASP Top 10** relevance where applicable

For each finding:
- Severity: Critical / High / Medium / Low
- Line number
- Explanation of the risk
- A secure code replacement

End with a prioritised remediation checklist.

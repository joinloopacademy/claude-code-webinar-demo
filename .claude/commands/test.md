Generate comprehensive pytest tests for the function or file I specify.

For each function, write:
1. **Happy path** — normal expected usage
2. **Edge cases** — empty input, zero, None, boundary values
3. **Error cases** — invalid input, exceptions that should be raised

Use pytest fixtures where appropriate. Add type hints and docstrings to tests.
Group related tests in a class named `Test<FunctionName>`.

After writing the tests, run them with `pytest -v --tb=short` and fix any failures.

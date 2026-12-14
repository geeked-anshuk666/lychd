# `tests.integration.cli.test_diagnostics`

File: `src/backend/tests/integration/cli/test_diagnostics.py` (55 lines) · group: test

> Verify CLI logging on a terminal and through a pipe.

## Imports

Internal: `lychd.cli`, `lychd.cli.commands`

External packages: `json`, `pathlib`, `pytest`, `subprocess`, `sys`

Imported lazily (inside a function or `TYPE_CHECKING`): none

Imported by: nobody

## Symbols

### def `test_cli_diagnostics_follow_stderr(*, terminal: bool) -> None` · line 15

id: `tests.integration.cli.test_diagnostics.test_cli_diagnostics_follow_stderr`

Keep command output on stdout and render a structured event for stderr's destination.

- decorated by: `pytest.mark.integration`, `pytest.mark.parametrize`
- calls: `json.loads`, `pathlib.Path`, `subprocess.run`
- reads: `sys.executable`
- parameters: `terminal` (bool)
- local variables: `event`, `program`, `result`

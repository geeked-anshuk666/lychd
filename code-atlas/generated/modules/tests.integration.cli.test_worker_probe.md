# `tests.integration.cli.test_worker_probe`

File: `src/backend/tests/integration/cli/test_worker_probe.py` (36 lines) · group: test

> Check the operator's worker-probe command when PostgreSQL is disabled.

## Imports

Internal: none

External packages: `os`, `pathlib`, `pytest`, `subprocess`, `sys`

Imported lazily (inside a function or `TYPE_CHECKING`): none

Imported by: nobody

## Symbols

### def `test_worker_probe_requires_postgres(tmp_path: Path) -> None` · line 12

id: `tests.integration.cli.test_worker_probe.test_worker_probe_requires_postgres`

Run the operator command in the memory profile and check its exit status.

- decorated by: `pytest.mark.integration`
- calls: `subprocess.run`
- reads: `os.environ`, `sys.executable`
- parameters: `tmp_path` (Path)
- local variables: `env`, `result`

# `e2e.test_worker`

File: `e2e/test_worker.py` (90 lines) · group: test

> Verify the installed worker CLI against a fresh PostgreSQL container.

## Imports

Internal: none

External packages: `collections`, `json`, `os`, `pathlib`, `pytest`, `secrets`, `subprocess`, `sys`, `testcontainers`, `time`, `uuid`

Imported lazily (inside a function or `TYPE_CHECKING`): none

Imported by: nobody

## Symbols

### def `postgres() -> Iterator[str]` · line 18

id: `e2e.test_worker.postgres`

Start an empty database dedicated to this test.

- decorated by: `pytest.fixture`
- calls: `secrets.token_hex`, `testcontainers.community.postgres.PostgresContainer`
- local variables: `database`

### def `test_external_worker_probe(postgres: str, tmp_path: Path) -> None` · line 29

id: `e2e.test_worker.test_external_worker_probe`

Migrate an empty database and read the worker's durable receipt after it exits.

- decorated by: `pytest.mark.container`
- calls: `e2e.test_worker.test_external_worker_probe.command`, `json.loads`, `pytest.fail`, `subprocess.Popen`, `time.monotonic`, `time.sleep`, `uuid.UUID`
- reads: `os.environ`, `subprocess.STDOUT`, `subprocess.TimeoutExpired`, `sys.executable`
- parameters: `postgres` (str), `tmp_path` (Path)
- local variables: `cli`, `deadline`, `env`, `log`, `record`, `task_id`, `worker`, `worker_log`

### def `command(*args: str) -> str` · line 47

id: `e2e.test_worker.test_external_worker_probe.command`

Run a separate CLI process and return stdout.

- calls: `subprocess.run`
- reads: `subprocess.PIPE`
- calls by: `e2e.test_worker.test_external_worker_probe`
- parameters: `args` (str)

## Call graph (internal only, first 60 edges)

```mermaid
flowchart LR
  n0["test_external_worker_probe"] -->|calls| n1["e2e.test_worker.test_external_worker_probe.command"]
```

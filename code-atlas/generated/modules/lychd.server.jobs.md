# `lychd.server.jobs`

File: `src/backend/lychd/server/jobs.py` (29 lines) · group: source

> Operator diagnostics run by the external PostgreSQL worker.

## Imports

Internal: none

External packages: `litestar_queues`, `uuid`

Imported lazily (inside a function or `TYPE_CHECKING`): none

Imported by: `lychd.cli.worker`

## Symbols

### def `probe_worker() -> dict[str, str]` · line 9

id: `lychd.server.jobs.probe_worker`

Read the claimed task from the worker's own database connection.

- decorated by: `litestar_queues.task`
- calls: `litestar_queues.get_default_service`, `litestar_queues.require_current_task_context`, `uuid.UUID`
- reads by: `lychd.cli.worker._probe`
- local variables: `context`, `msg`, `record`, `service`

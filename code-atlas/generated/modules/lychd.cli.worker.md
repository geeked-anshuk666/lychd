# `lychd.cli.worker`

File: `src/backend/lychd/cli/worker.py` (61 lines) · group: source

> Submit a worker probe or retrieve its persisted result by task ID.

## Imports

Internal: `lychd.server.jobs`, `lychd.server.jobs.probe_worker`

External packages: `asyncio`, `click`, `json`, `litestar`, `litestar_queues`, `typing`, `uuid`

Imported lazily (inside a function or `TYPE_CHECKING`): `litestar`, `uuid`

Imported by: `lychd.server.core`

## Symbols

### def `worker_probe(app: Litestar, task_id: UUID | None) -> None` · line 22

id: `lychd.cli.worker.worker_probe`

Queue a probe and print its ID, or look up a previous probe by ID.

- decorated by: `click.argument`, `click.command`
- calls: `asyncio.run`, `click.ClickException`, `click.echo`, `lychd.cli.worker._probe`
- reads: `litestar_queues.QueuePlugin`
- reads by: `lychd.server.core.AppInit.on_cli_init`
- parameters: `app` (Litestar), `task_id` (UUID | None)
- local variables: `msg`, `plugin`

### def `_probe(plugin: QueuePlugin, task_id: UUID | None) -> str` · line 40

id: `lychd.cli.worker._probe`

Enqueue a probe or read its status using a short-lived producer connection.

- calls: `click.ClickException`, `json.dumps`
- reads: `lychd.server.jobs.probe_worker`
- calls by: `lychd.cli.worker.worker_probe`
- parameters: `plugin` (QueuePlugin), `task_id` (UUID | None)
- local variables: `msg`, `probe`, `record`, `service`

## Call graph (internal only, first 60 edges)

```mermaid
flowchart LR
  n0["worker_probe"] -->|calls| n1["cli.worker._probe"]
```

# `lychd.config.jobs`

File: `src/backend/lychd/config/jobs.py` (38 lines) · group: source

> Configure the external worker and its PostgreSQL queue from [server.jobs].

## Imports

Internal: none

External packages: `advanced_alchemy`, `litestar_queues`, `pydantic`, `typing`

Imported lazily (inside a function or `TYPE_CHECKING`): `advanced_alchemy`, `litestar_queues`

Imported by: `lychd.config.server`, `lychd.server.plugins`

## Symbols

### class `ServerJobsSettings(BaseModel)` · line 14

id: `lychd.config.jobs.ServerJobsSettings`

Concurrency settings for a dedicated queue worker.

- inherits: `pydantic.BaseModel`
- calls: `pydantic.Field`
- annotated as by: `lychd.config.jobs.build_queue_config::settings`, `lychd.config.server.ServerSettings.jobs`
- reads by: `lychd.config.server.ServerSettings`

### field `max_concurrency: int` · line 17

id: `lychd.config.jobs.ServerJobsSettings.max_concurrency`

- reads by: `lychd.config.jobs.build_queue_config`
- writes by: `tests.integration.test_app.test_postgres_queue_shares_database_with_external_worker`

### def `build_queue_config(settings: ServerJobsSettings, database: SQLAlchemyAsyncConfig) -> QueueConfig` · line 20

id: `lychd.config.jobs.build_queue_config`

Use the server database for jobs consumed by a separate worker process.

- calls: `litestar_queues.QueueConfig`, `litestar_queues.WorkerConfig`, `litestar_queues.backends.advanced_alchemy.SQLAlchemyBackendConfig`
- reads: `lychd.config.jobs.ServerJobsSettings.max_concurrency`
- calls by: `lychd.server.plugins.build_plugins`
- parameters: `database` (SQLAlchemyAsyncConfig), `settings` (ServerJobsSettings)

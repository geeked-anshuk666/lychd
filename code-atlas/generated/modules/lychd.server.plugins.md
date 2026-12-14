# `lychd.server.plugins`

File: `src/backend/lychd/server/plugins.py` (51 lines) · group: source

> Build the ordered Litestar plugins for one application instance.

## Imports

Internal: `lychd.config.db`, `lychd.config.db.build_database_config`, `lychd.config.jobs`, `lychd.config.jobs.build_queue_config`, `lychd.config.logging`, `lychd.config.logging.build_structlog_config`, `lychd.config.server`, `lychd.config.server.ServerSettings`, `lychd.lib.exceptions`, `lychd.lib.exceptions.build_problem_details_config`

External packages: `advanced_alchemy`, `litestar`, `litestar_granian`, `litestar_queues`, `typing`

Imported lazily (inside a function or `TYPE_CHECKING`): `advanced_alchemy`, `litestar`, `litestar_granian`, `litestar_queues`, `lychd.config.db`, `lychd.config.db.build_database_config`, `lychd.config.jobs`, `lychd.config.jobs.build_queue_config`, `lychd.config.logging`, `lychd.config.logging.build_structlog_config`, `lychd.config.server`, `lychd.config.server.ServerSettings`, `lychd.lib.exceptions`, `lychd.lib.exceptions.build_problem_details_config`

Imported by: `lychd.server.core`

## Symbols

### def `build_plugins(settings: ServerSettings) -> list[PluginProtocol]` · line 13

id: `lychd.server.plugins.build_plugins`

Create the server plugins, enabling SQLAlchemy and the job queue with PostgreSQL.

- calls: `advanced_alchemy.extensions.litestar.SQLAlchemyPlugin`, `litestar.plugins.problem_details.ProblemDetailsPlugin`, `litestar.plugins.structlog.StructlogPlugin`, `litestar_granian.GranianPlugin`, `litestar_queues.QueuePlugin`, `lychd.config.db.build_database_config`, `lychd.config.jobs.build_queue_config`, `lychd.config.logging.build_structlog_config`, `lychd.lib.exceptions.build_problem_details_config`
- reads: `litestar.plugins.PluginProtocol`, `lychd.config.server.ServerSettings.database`, `lychd.config.server.ServerSettings.jobs`, `lychd.config.server.ServerSettings.logging`, `lychd.config.server.WebSettings.csrf_cookie_name`, `lychd.config.server.WebSettings.debug`
- calls by: `lychd.server.core.AppInit.on_app_init`
- parameters: `settings` (ServerSettings)
- local variables: `database_config`, `plugins`

## Call graph (internal only, first 60 edges)

```mermaid
flowchart LR
  n0["build_plugins"] -->|calls| n1["config.db.build_database_config"]
  n0["build_plugins"] -->|calls| n2["config.jobs.build_queue_config"]
  n0["build_plugins"] -->|calls| n3["config.logging.build_structlog_config"]
  n0["build_plugins"] -->|calls| n4["lib.exceptions.build_problem_details_config"]
```

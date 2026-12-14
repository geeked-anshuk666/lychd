# `lychd.app`

File: `src/backend/lychd/app.py` (32 lines) · group: source

> Create the ASGI application for the lychd.app:create_app entry point.

## Imports

Internal: `lychd.config.settings`, `lychd.config.settings.get_settings`, `lychd.server.core`, `lychd.server.core.AppInit`, `lychd.server.core.health`

External packages: `litestar`, `typing`

Imported lazily (inside a function or `TYPE_CHECKING`): `litestar`, `lychd.config.settings`, `lychd.config.settings.get_settings`

Imported by: `tests.integration.nexus.test_files`, `tests.integration.test_app`, `tests.unit.test_app_import`

## Symbols

### variable `__all__` · line 12

id: `lychd.app.__all__`


### def `create_app() -> Litestar` · line 15

id: `lychd.app.create_app`

Load server settings and initialize the HTTP application.

- instantiates: `lychd.server.core.AppInit`
- calls: `litestar.Litestar`, `lychd.config.settings.get_settings`
- calls by: `tests.integration.nexus.test_files._client`, `tests.integration.nexus.test_files.test_http_routes_declare_access`, `tests.integration.test_app._request_error`, `tests.integration.test_app.test_file_preview_is_private_in_http_logs`, `tests.integration.test_app.test_health_route`, `tests.integration.test_app.test_http_logs_mask_tokens`, `tests.integration.test_app.test_memory_profile_skips_database_and_queue`, `tests.integration.test_app.test_postgres_queue_shares_database_with_external_worker`
- local variables: `settings`

## Call graph (internal only, first 60 edges)

```mermaid
flowchart LR
  n0["create_app"] -->|calls| n1["config.settings.get_settings"]
  n0["create_app"] -->|instantiates| n2["server.core.AppInit"]
```

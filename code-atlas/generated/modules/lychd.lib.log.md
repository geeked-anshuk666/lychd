# `lychd.lib.log`

File: `src/backend/lychd/lib/log.py` (30 lines) · group: source

> Use log_server_error to record exceptions from Litestar connections.

## Imports

Internal: `lychd.lib.exceptions`, `lychd.lib.exceptions.get_error_status`

External packages: `http`, `litestar`, `sys`, `typing`

Imported lazily (inside a function or `TYPE_CHECKING`): `litestar`

Imported by: `lychd.config.logging`

## Symbols

### def `log_server_error(logger: Logger, scope: Scope, _stack_trace: list[str]) -> None` · line 15

id: `lychd.lib.log.log_server_error`

Log the active exception with its traceback and omit expected HTTP client errors.

- calls: `sys.exception`, `lychd.lib.exceptions.get_error_status`
- reads: `http.HTTPStatus.BAD_REQUEST`, `http.HTTPStatus.INTERNAL_SERVER_ERROR`
- reads by: `lychd.config.logging._build_logging_config`
- parameters: `_stack_trace` (list[str]), `logger` (Logger), `scope` (Scope)
- local variables: `error`

## Call graph (internal only, first 60 edges)

```mermaid
flowchart LR
  n0["log_server_error"] -->|calls| n1["lib.exceptions.get_error_status"]
```

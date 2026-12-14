# `lychd.config.logging`

File: `src/backend/lychd/config/logging.py` (154 lines) · group: source

> Configure CLI diagnostics and the Litestar HTTP and application loggers.

## Imports

Internal: `lychd.config.server`, `lychd.config.server.LoggingSettings`, `lychd.lib.log`, `lychd.lib.log.log_server_error`

External packages: `json`, `litestar`, `logging`, `structlog`, `sys`, `typing`

Imported lazily (inside a function or `TYPE_CHECKING`): `litestar`, `structlog`, `lychd.config.server`, `lychd.config.server.LoggingSettings`, `lychd.lib.log`, `lychd.lib.log.log_server_error`

Imported by: `lychd.__main__`, `lychd.config.components`, `lychd.server.plugins`

## Symbols

### def `configure_cli_logging() -> None` · line 18

id: `lychd.config.logging.configure_cli_logging`

Write structlog events to stderr as terminal text or newline-delimited JSON.

- calls: `structlog.WriteLoggerFactory`, `structlog.configure`, `structlog.dev.ConsoleRenderer`, `structlog.make_filtering_bound_logger`, `structlog.processors.EventRenamer`, `structlog.processors.JSONRenderer`, `structlog.processors.TimeStamper`, `sys.stderr.isatty`
- reads: `logging.INFO`, `structlog.contextvars.merge_contextvars`, `structlog.dev.plain_traceback`, `structlog.processors.add_log_level`, `structlog.processors.format_exc_info`, `structlog.typing.Processor`, `sys.stderr`
- calls by: `lychd.__main__.main`
- local variables: `processors`

### def `build_structlog_config(settings: LoggingSettings, *, csrf_cookie_name: str | None=None) -> StructlogConfig` · line 45

id: `lychd.config.logging.build_structlog_config`

Build the HTTP logging plugin configuration.

- calls: `litestar.middleware.logging.LoggingMiddlewareConfig`, `litestar.plugins.structlog.StructlogConfig`, `sys.stderr.isatty`, `sys.stdout.isatty`, `lychd.config.logging._build_logging_config`
- reads: `litestar.config.csrf.CSRFConfig.cookie_name`, `litestar.config.csrf.CSRFConfig.header_name`, `lychd.config.server.LoggingSettings.json_format`, `lychd.config.server.LoggingSettings.request_fields`, `lychd.config.server.LoggingSettings.response_fields`
- calls by: `lychd.server.plugins.build_plugins`
- parameters: `csrf_cookie_name` (str | None), `settings` (LoggingSettings)
- local variables: `as_json`, `cookie_name`, `is_tty`, `middleware`

### def `_build_logging_config(settings: LoggingSettings, *, as_json: bool) -> StructLoggingConfig` · line 80

id: `lychd.config.logging._build_logging_config`

Build the shared structlog and standard-library logging configuration.

- calls: `litestar.logging.config.LoggingConfig`, `litestar.logging.config.StructLoggingConfig`, `litestar.logging.config.default_structlog_processors`, `litestar.logging.config.default_structlog_standard_lib_processors`, `logging.getLevelNamesMapping`, `structlog.WriteLoggerFactory`, `structlog.dev.ConsoleRenderer`, `structlog.dev.RichTracebackFormatter`, `structlog.make_filtering_bound_logger`, `structlog.processors.EventRenamer`, `sys.stderr.isatty`
- reads: `json.dumps`, `logging.INFO`, `structlog.processors.format_exc_info`, `sys.stderr`, `lychd.config.server.LoggingSettings.granian_level`, `lychd.config.server.LoggingSettings.level`, `lychd.config.server.LoggingSettings.pydantic_ai_level`, `lychd.config.server.LoggingSettings.queues_level`, `lychd.config.server.LoggingSettings.sqlalchemy_level`, `lychd.lib.log.log_server_error`
- calls by: `lychd.config.logging.build_structlog_config`
- parameters: `as_json` (bool), `settings` (LoggingSettings)
- local variables: `level`, `levels`, `name`, `processors`, `renderer`, `stdlib`, `stdlib_processors`

## Call graph (internal only, first 60 edges)

```mermaid
flowchart LR
  n0["build_structlog_config"] -->|calls| n1["config.logging._build_logging_config"]
```

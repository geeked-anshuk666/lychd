# `tests.integration.test_app`

File: `src/backend/tests/integration/test_app.py` (319 lines) · group: test

> Verify ASGI startup, plugin registration, and HTTP liveness.

## Imports

Internal: `lychd`, `lychd.app`, `lychd.config`, `lychd.config.server`, `lychd.config.server.ServerSettings`, `lychd.config.settings`

External packages: `advanced_alchemy`, `http`, `httpx2`, `litestar`, `litestar_queues`, `pathlib`, `pydantic`, `pytest`, `structlog`, `unittest`

Imported lazily (inside a function or `TYPE_CHECKING`): none

Imported by: nobody

## Symbols

### def `server_settings(monkeypatch: pytest.MonkeyPatch) -> ServerSettings` · line 26

id: `tests.integration.test_app.server_settings`

Supply in-memory settings and preserve the test runner's logging configuration.

- decorated by: `pytest.fixture`
- instantiates: `lychd.config.settings.Settings`
- calls: `unittest.mock.Mock`
- reads: `lychd.config.settings._SettingsValues.server`
- annotated as: `lychd.config.server.ServerSettings`
- reads by: `tests.integration.test_app.test_http_logs_mask_tokens.send_tokens`
- parameters: `monkeypatch` (pytest.MonkeyPatch)
- local variables: `configured`

### def `test_memory_profile_skips_database_and_queue(server_settings: ServerSettings) -> None` · line 43

id: `tests.integration.test_app.test_memory_profile_skips_database_and_queue`

Keep the memory profile usable without a PostgreSQL service.

- decorated by: `pytest.mark.integration`
- calls: `lychd.app.create_app`
- reads: `advanced_alchemy.extensions.litestar.SQLAlchemyPlugin`, `litestar_queues.QueuePlugin`
- writes: `lychd.config.db.DatabaseSettings.profile`
- parameters: `server_settings` (ServerSettings)
- local variables: `plugin`

### def `test_postgres_queue_shares_database_with_external_worker(server_settings: ServerSettings) -> None` · line 55

id: `tests.integration.test_app.test_postgres_queue_shares_database_with_external_worker`

Use the web database and apply the configured concurrency to the dedicated worker.

- decorated by: `pytest.mark.integration`
- calls: `lychd.app.create_app`
- reads: `advanced_alchemy.extensions.litestar.SQLAlchemyPlugin`, `litestar_queues.QueuePlugin`, `litestar_queues.backends.advanced_alchemy.SQLAlchemyBackendConfig`
- writes: `lychd.config.db.DatabaseSettings.profile`, `lychd.config.jobs.ServerJobsSettings.max_concurrency`
- parameters: `server_settings` (ServerSettings)
- local variables: `plugins`, `queue`

### def `test_health_route() -> None` · line 75

id: `tests.integration.test_app.test_health_route`

Run the app lifespan and check the response to GET /health.

- decorated by: `pytest.mark.asyncio`, `pytest.mark.integration`, `pytest.mark.usefixtures`
- calls: `httpx2.ASGITransport`, `httpx2.AsyncClient`, `lychd.app.create_app`
- local variables: `application`, `client`, `response`, `transport`

### def `test_http_logs_mask_tokens(server_settings: ServerSettings, *, verbose: bool) -> None` · line 90

id: `tests.integration.test_app.test_http_logs_mask_tokens`

Keep CSRF and authentication tokens out of both HTTP log events.

- decorated by: `pytest.mark.asyncio`, `pytest.mark.integration`, `pytest.mark.parametrize`
- calls: `httpx2.ASGITransport`, `httpx2.AsyncClient`, `structlog.testing.capture_logs`, `lychd.app.create_app`
- reads: `tests.integration.test_app.test_http_logs_mask_tokens.send_tokens`
- writes: `lychd.config.server.LoggingSettings.request_fields`, `lychd.config.server.LoggingSettings.response_fields`, `lychd.config.server.WebSettings.csrf_cookie_name`
- parameters: `server_settings` (ServerSettings), `verbose` (bool)
- local variables: `application`, `client`, `entry`, `headers`, `logs`, `request_log`, `response`, `response_log`, `transport`

### def `send_tokens() -> LitestarResponse[str]` · line 103

id: `tests.integration.test_app.test_http_logs_mask_tokens.send_tokens`

Return a known token in both response fields to exercise the log middleware.

- decorated by: `litestar.get`
- calls: `litestar.Response`
- reads: `tests.integration.test_app.server_settings`
- reads by: `tests.integration.test_app.test_http_logs_mask_tokens`
- local variables: `response`

### def `test_file_preview_is_private_in_http_logs(server_settings: ServerSettings, tmp_path: Path, *, log_body: bool) -> None` · line 142

id: `tests.integration.test_app.test_file_preview_is_private_in_http_logs`

Keep operator content out of HTTP logs while preserving ordinary route logging.

- decorated by: `pytest.mark.asyncio`, `pytest.mark.integration`, `pytest.mark.parametrize`
- calls: `httpx2.ASGITransport`, `httpx2.AsyncClient`, `pydantic.SecretStr`, `structlog.testing.capture_logs`, `lychd.app.create_app`, `lychd.config.settings.get_settings`
- writes: `lychd.config.server.LoggingSettings.response_fields`, `lychd.config.server.WebSettings.nexus_read_token`
- parameters: `log_body` (bool), `server_settings` (ServerSettings), `tmp_path` (Path)
- local variables: `client`, `entry`, `file`, `logs`, `requests`, `response`, `responses`, `transport`

### def `_request_error(error: Exception) -> Response` · line 175

id: `tests.integration.test_app._request_error`

Request a test-only route that raises the supplied exception.

- calls: `httpx2.ASGITransport`, `httpx2.AsyncClient`, `lychd.app.create_app`
- reads: `tests.integration.test_app._request_error.raise_error`
- calls by: `tests.integration.test_app.test_failure_response_and_error_log`, `tests.integration.test_app.test_http_exception_response`, `tests.integration.test_app.test_unexpected_error_debug_response`
- parameters: `error` (Exception)
- local variables: `application`, `client`, `transport`

### def `raise_error() -> None` · line 186

id: `tests.integration.test_app._request_error.raise_error`

Raise the exception under test.

- decorated by: `litestar.get`
- reads by: `tests.integration.test_app._request_error`

### def `test_http_exception_response(error: HTTPException, expected: dict[str, object]) -> None` · line 253

id: `tests.integration.test_app.test_http_exception_response`

Verify the application's Problem Details conversion through an HTTP request.

- decorated by: `pytest.mark.asyncio`, `pytest.mark.integration`, `pytest.mark.parametrize`, `pytest.mark.usefixtures`
- calls: `tests.integration.test_app._request_error`
- parameters: `error` (HTTPException), `expected` (dict[str, object])
- local variables: `name`, `response`, `value`

### def `test_failure_response_and_error_log(error: Exception, status: HTTPStatus, server_settings: ServerSettings) -> None` · line 282

id: `tests.integration.test_app.test_failure_response_and_error_log`

Check public problem details and error-log counts for server and client failures.

- decorated by: `pytest.mark.asyncio`, `pytest.mark.integration`, `pytest.mark.parametrize`
- calls: `structlog.testing.capture_logs`, `tests.integration.test_app._request_error`
- reads: `advanced_alchemy.exceptions.RepositoryError`, `http.HTTPStatus.INTERNAL_SERVER_ERROR`
- writes: `lychd.config.db.DatabaseSettings.profile`
- parameters: `error` (Exception), `server_settings` (ServerSettings), `status` (HTTPStatus)
- local variables: `entry`, `errors`, `logs`, `response`

### def `test_unexpected_error_debug_response(server_settings: ServerSettings) -> None` · line 307

id: `tests.integration.test_app.test_unexpected_error_debug_response`

Check that the debug profile serves Litestar's traceback for unexpected failures.

- decorated by: `pytest.mark.asyncio`, `pytest.mark.integration`
- calls: `tests.integration.test_app._request_error`
- reads: `http.HTTPStatus.INTERNAL_SERVER_ERROR`
- writes: `lychd.config.server.WebSettings.debug`
- parameters: `server_settings` (ServerSettings)
- local variables: `response`

## Call graph (internal only, first 60 edges)

```mermaid
flowchart LR
  n0["server_settings"] -->|instantiates| n1["config.settings.Settings"]
  n2["test_memory_profile_skips_database_and_queue"] -->|calls| n3["app.create_app"]
  n2["test_memory_profile_skips_database_and_queue"] -->|writes| n4["config.db.DatabaseSettings.profile"]
  n5["test_postgres_queue_shares_database_with_external_worker"] -->|calls| n3["app.create_app"]
  n5["test_postgres_queue_shares_database_with_external_worker"] -->|writes| n4["config.db.DatabaseSettings.profile"]
  n5["test_postgres_queue_shares_database_with_external_worker"] -->|writes| n6["config.jobs.ServerJobsSettings.max_concurrency"]
  n7["test_health_route"] -->|calls| n3["app.create_app"]
  n8["test_http_logs_mask_tokens"] -->|calls| n3["app.create_app"]
  n8["test_http_logs_mask_tokens"] -->|writes| n9["config.server.LoggingSettings.request_fields"]
  n8["test_http_logs_mask_tokens"] -->|writes| n10["config.server.LoggingSettings.response_fields"]
  n8["test_http_logs_mask_tokens"] -->|writes| n11["config.server.WebSettings.csrf_cookie_name"]
  n12["test_file_preview_is_private_in_http_logs"] -->|calls| n3["app.create_app"]
  n12["test_file_preview_is_private_in_http_logs"] -->|writes| n10["config.server.LoggingSettings.response_fields"]
  n12["test_file_preview_is_private_in_http_logs"] -->|writes| n13["config.server.WebSettings.nexus_read_token"]
  n12["test_file_preview_is_private_in_http_logs"] -->|calls| n14["config.settings.get_settings"]
  n15["_request_error"] -->|calls| n3["app.create_app"]
  n16["test_http_exception_response"] -->|calls| n15["tests.integration.test_app._request_error"]
  n17["test_failure_response_and_error_log"] -->|writes| n4["config.db.DatabaseSettings.profile"]
  n17["test_failure_response_and_error_log"] -->|calls| n15["tests.integration.test_app._request_error"]
  n18["test_unexpected_error_debug_response"] -->|writes| n19["config.server.WebSettings.debug"]
  n18["test_unexpected_error_debug_response"] -->|calls| n15["tests.integration.test_app._request_error"]
```

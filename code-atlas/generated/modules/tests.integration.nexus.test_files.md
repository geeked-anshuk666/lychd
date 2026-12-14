# `tests.integration.nexus.test_files`

File: `src/backend/tests/integration/nexus/test_files.py` (162 lines) · group: test

> Verify the Nexus read grant, OS file boundary, and error responses through Vessel's HTTP API.

## Imports

Internal: `lychd.app`, `lychd.app.create_app`, `lychd.config`, `lychd.config.settings`, `lychd.system.file_preview`, `lychd.system.file_preview.PREVIEW_LIMIT`

External packages: `httpx2`, `json`, `litestar`, `os`, `pathlib`, `pytest`

Imported lazily (inside a function or `TYPE_CHECKING`): none

Imported by: nobody

## Symbols

### def `workspace(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> Path` · line 17

id: `tests.integration.nexus.test_files.workspace`

Configure private test roots and an operator credential for the normal app factory.

- decorated by: `pytest.fixture`
- calls: `json.dumps`
- parameters: `monkeypatch` (pytest.MonkeyPatch), `tmp_path` (Path)
- local variables: `root`

### def `_client() -> AsyncClient` · line 37

id: `tests.integration.nexus.test_files._client`

Create the HTTP client for the application loaded from this test's settings.

- calls: `httpx2.ASGITransport`, `httpx2.AsyncClient`, `lychd.app.create_app`
- calls by: `tests.integration.nexus.test_files.test_file_preview_grants`, `tests.integration.nexus.test_files.test_preview_checks_link_destination`, `tests.integration.nexus.test_files.test_preview_requires_configured_grants`, `tests.integration.nexus.test_files.test_preview_response_limits`
- local variables: `transport`

### def `test_http_routes_declare_access() -> None` · line 53

id: `tests.integration.nexus.test_files.test_http_routes_declare_access`

Keep the public health endpoint explicit and require a documented guard on other application handlers.

- decorated by: `pytest.mark.integration`, `pytest.mark.usefixtures`
- calls: `lychd.app.create_app`
- reads: `litestar.routes.HTTPRoute`
- local variables: `handler`, `route`

### def `test_file_preview_grants(workspace: Path, monkeypatch: pytest.MonkeyPatch) -> None` · line 70

id: `tests.integration.nexus.test_files.test_file_preview_grants`

Read both kinds of granted root and reject files or credentials outside the grant.

- decorated by: `pytest.mark.asyncio`, `pytest.mark.integration`
- calls: `json.dumps`, `tests.integration.nexus.test_files._client`
- parameters: `monkeypatch` (pytest.MonkeyPatch), `workspace` (Path)
- local variables: `authorization`, `client`, `denied`, `outside`, `path`, `response`, `root`, `unauthenticated`, `work`

### def `test_preview_requires_configured_grants(workspace: Path, monkeypatch: pytest.MonkeyPatch) -> None` · line 105

id: `tests.integration.nexus.test_files.test_preview_requires_configured_grants`

Keep the endpoint closed when either the roots or the operator token are missing.

- decorated by: `pytest.mark.asyncio`, `pytest.mark.integration`
- calls: `json.dumps`, `tests.integration.nexus.test_files._client`
- parameters: `monkeypatch` (pytest.MonkeyPatch), `workspace` (Path)
- local variables: `client`, `path`

### def `test_preview_response_limits(workspace: Path) -> None` · line 125

id: `tests.integration.nexus.test_files.test_preview_response_limits`

Distinguish missing, oversized and binary files and allow a file at the byte limit.

- decorated by: `pytest.mark.asyncio`, `pytest.mark.integration`
- calls: `tests.integration.nexus.test_files._client`
- reads: `lychd.system.file_preview.PREVIEW_LIMIT`
- parameters: `workspace` (Path)
- local variables: `client`, `contents`, `path`, `response`, `status`

### def `test_preview_checks_link_destination(workspace: Path) -> None` · line 146

id: `tests.integration.nexus.test_files.test_preview_checks_link_destination`

Reject a link whose target is outside the configured root.

- decorated by: `pytest.mark.asyncio`, `pytest.mark.integration`
- calls: `pytest.skip`, `tests.integration.nexus.test_files._client`
- reads: `os.name`
- parameters: `workspace` (Path)
- local variables: `client`, `link`, `target`

## Call graph (internal only, first 60 edges)

```mermaid
flowchart LR
  n0["_client"] -->|calls| n1["app.create_app"]
  n2["test_http_routes_declare_access"] -->|calls| n1["app.create_app"]
  n3["test_file_preview_grants"] -->|calls| n0["tests.integration.nexus.test_files._client"]
  n4["test_preview_requires_configured_grants"] -->|calls| n0["tests.integration.nexus.test_files._client"]
  n5["test_preview_response_limits"] -->|calls| n0["tests.integration.nexus.test_files._client"]
  n6["test_preview_checks_link_destination"] -->|calls| n0["tests.integration.nexus.test_files._client"]
```

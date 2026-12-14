# `tests.integration.nexus.test_nexus_sandbox`

File: `src/backend/tests/integration/nexus/test_nexus_sandbox.py` (73 lines) · group: test

> Exercise the Nexus Sandbox HTTP contracts through Vessel's normal routes.

## Imports

Internal: `lychd.config.execution`, `lychd.config.execution.ExecutionSettings`, `lychd.config.server`, `lychd.config.server.ServerSettings`, `lychd.config.settings`, `lychd.config.settings.LychdSettings`, `lychd.server.core`, `lychd.server.core.AppInit`

External packages: `litestar`, `pathlib`, `pydantic`, `pytest`, `typing`

Imported lazily (inside a function or `TYPE_CHECKING`): `pathlib`

Imported by: nobody

## Symbols

### variable `PREFIX` · line 20

id: `tests.integration.nexus.test_nexus_sandbox.PREFIX`

- reads by: `tests.integration.nexus.test_nexus_sandbox.test_picker_lists_metadata_and_maps_input_errors`, `tests.integration.nexus.test_nexus_sandbox.test_sandbox_routes_report_settings_and_require_operator`

### variable `OPERATOR_HEADERS` · line 21

id: `tests.integration.nexus.test_nexus_sandbox.OPERATOR_HEADERS`

- reads by: `tests.integration.nexus.test_nexus_sandbox.test_picker_lists_metadata_and_maps_input_errors`, `tests.integration.nexus.test_nexus_sandbox.test_sandbox_routes_report_settings_and_require_operator`

### def `test_sandbox_routes_report_settings_and_require_operator(tmp_path: Path) -> None` · line 25

id: `tests.integration.nexus.test_nexus_sandbox.test_sandbox_routes_report_settings_and_require_operator`

Keep the preview token scoped to previews and expose only configured state.

- decorated by: `pytest.mark.integration`
- instantiates: `lychd.config.execution.ExecutionSettings`, `lychd.config.server.ServerSettings`, `lychd.config.settings.LychdSettings`, `lychd.server.core.AppInit`
- calls: `litestar.Litestar`, `litestar.testing.TestClient`, `pydantic.SecretStr`
- reads: `tests.integration.nexus.test_nexus_sandbox.OPERATOR_HEADERS`, `tests.integration.nexus.test_nexus_sandbox.PREFIX`
- writes: `lychd.config.server.WebSettings.nexus_operator_token`, `lychd.config.server.WebSettings.nexus_read_token`
- parameters: `tmp_path` (Path)
- local variables: `client`, `cmd`, `denied`, `endpoint`, `execution`, `paths`, `result`, `settings`, `view`, `workspace`

### def `test_picker_lists_metadata_and_maps_input_errors(tmp_path: Path) -> None` · line 56

id: `tests.integration.nexus.test_nexus_sandbox.test_picker_lists_metadata_and_maps_input_errors`

List a real directory and report predictable errors for picker input.

- decorated by: `pytest.mark.integration`
- instantiates: `lychd.config.server.ServerSettings`, `lychd.server.core.AppInit`
- calls: `litestar.Litestar`, `litestar.testing.TestClient`, `pydantic.SecretStr`
- reads: `tests.integration.nexus.test_nexus_sandbox.OPERATOR_HEADERS`, `tests.integration.nexus.test_nexus_sandbox.PREFIX`
- writes: `lychd.config.server.WebSettings.nexus_operator_token`
- parameters: `tmp_path` (Path)
- local variables: `client`, `error`, `input_path`, `note`, `response`, `settings`, `status`

## Call graph (internal only, first 60 edges)

```mermaid
flowchart LR
  n0["test_sandbox_routes_report_settings_and_require_operator"] -->|instantiates| n1["config.execution.ExecutionSettings"]
  n0["test_sandbox_routes_report_settings_and_require_operator"] -->|instantiates| n2["config.server.ServerSettings"]
  n0["test_sandbox_routes_report_settings_and_require_operator"] -->|writes| n3["config.server.WebSettings.nexus_operator_token"]
  n0["test_sandbox_routes_report_settings_and_require_operator"] -->|writes| n4["config.server.WebSettings.nexus_read_token"]
  n0["test_sandbox_routes_report_settings_and_require_operator"] -->|instantiates| n5["config.settings.LychdSettings"]
  n0["test_sandbox_routes_report_settings_and_require_operator"] -->|instantiates| n6["server.core.AppInit"]
  n7["test_picker_lists_metadata_and_maps_input_errors"] -->|instantiates| n2["config.server.ServerSettings"]
  n7["test_picker_lists_metadata_and_maps_input_errors"] -->|writes| n3["config.server.WebSettings.nexus_operator_token"]
  n7["test_picker_lists_metadata_and_maps_input_errors"] -->|instantiates| n6["server.core.AppInit"]
```

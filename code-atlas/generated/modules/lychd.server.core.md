# `lychd.server.core`

File: `src/backend/lychd/server/core.py` (119 lines) · group: source

> Use AppInit to register HTTP components and CLI commands with Litestar.

## Imports

Internal: `lychd.__about__`, `lychd.__about__.__version__`, `lychd.cli.commands`, `lychd.cli.commands.COMMANDS`, `lychd.cli.worker`, `lychd.cli.worker.worker_probe`, `lychd.config.components`, `lychd.config.components.build_cors_config`, `lychd.config.components.build_csrf_config`, `lychd.config.execution`, `lychd.config.execution.ExecutionSettings`, `lychd.config.server`, `lychd.config.server.ServerSettings`, `lychd.config.settings`, `lychd.config.settings.LychdSettings`, `lychd.domain.altar.nexus.files`, `lychd.domain.altar.nexus.files.build_nexus_file_route`, `lychd.domain.altar.nexus.sandbox.execution.controllers`, `lychd.domain.altar.nexus.sandbox.execution.controllers.build_execution_route`, `lychd.domain.altar.nexus.sandbox.paths.controllers`, `lychd.domain.altar.nexus.sandbox.paths.controllers.build_paths_routes`, `lychd.domain.altar.nexus.security`, `lychd.domain.altar.nexus.security.NEXUS_SCHEMES`, `lychd.server.plugins`, `lychd.server.plugins.build_plugins`

External packages: `click`, `litestar`, `typing`

Imported lazily (inside a function or `TYPE_CHECKING`): `click`, `litestar`, `lychd.__about__`, `lychd.__about__.__version__`, `lychd.cli.commands`, `lychd.cli.commands.COMMANDS`, `lychd.cli.worker`, `lychd.cli.worker.worker_probe`, `lychd.config.components`, `lychd.config.components.build_cors_config`, `lychd.config.components.build_csrf_config`, `lychd.config.execution`, `lychd.config.execution.ExecutionSettings`, `lychd.config.server`, `lychd.config.server.ServerSettings`, `lychd.config.settings`, `lychd.config.settings.LychdSettings`, `lychd.domain.altar.nexus.files`, `lychd.domain.altar.nexus.files.build_nexus_file_route`, `lychd.domain.altar.nexus.sandbox.execution.controllers`, `lychd.domain.altar.nexus.sandbox.execution.controllers.build_execution_route`, `lychd.domain.altar.nexus.sandbox.paths.controllers`, `lychd.domain.altar.nexus.sandbox.paths.controllers.build_paths_routes`, `lychd.domain.altar.nexus.security`, `lychd.domain.altar.nexus.security.NEXUS_SCHEMES`, `lychd.server.plugins`, `lychd.server.plugins.build_plugins`

Imported by: `lychd.app`, `tests.integration.nexus.test_nexus_sandbox`

## Symbols

### def `health() -> dict[str, str]` · line 16

id: `lychd.server.core.health`

Report that the HTTP process is serving requests.

- reads by: `lychd.server.core.AppInit.on_app_init`

### class `AppInit` · line 25

id: `lychd.server.core.AppInit`

Register Litestar server components and application CLI commands.

- instantiates by: `lychd.app.create_app`, `tests.integration.nexus.test_nexus_sandbox.test_picker_lists_metadata_and_maps_input_errors`, `tests.integration.nexus.test_nexus_sandbox.test_sandbox_routes_report_settings_and_require_operator`

### method `__init__(self, settings: ServerSettings, *, paths: LychdSettings | None=None, execution: ExecutionSettings | None=None) -> None` · line 28

id: `lychd.server.core.AppInit.__init__`

Store the settings for this application instance.

- writes: `lychd.server.core.AppInit.execution`, `lychd.server.core.AppInit.paths`, `lychd.server.core.AppInit.settings`
- parameters: `execution` (ExecutionSettings | None), `paths` (LychdSettings | None), `settings` (ServerSettings)

### field `settings` · line 42

id: `lychd.server.core.AppInit.settings`

- writes by: `lychd.server.core.AppInit.__init__`
- reads by: `lychd.server.core.AppInit.on_app_init`

### field `paths` · line 43

id: `lychd.server.core.AppInit.paths`

- writes by: `lychd.server.core.AppInit.__init__`
- reads by: `lychd.server.core.AppInit.on_app_init`

### field `execution` · line 44

id: `lychd.server.core.AppInit.execution`

- writes by: `lychd.server.core.AppInit.__init__`
- reads by: `lychd.server.core.AppInit.on_app_init`

### method `on_app_init(self, app_config: AppConfig) -> AppConfig` · line 46

id: `lychd.server.core.AppInit.on_app_init`

Install the server plugins, middleware, health check, and Nexus file preview.

- instantiates: `lychd.config.execution.ExecutionSettings`, `lychd.config.settings.LychdSettings`
- calls: `litestar.get`, `litestar.openapi.config.OpenAPIConfig`, `litestar.openapi.spec.Components`, `lychd.config.components.build_cors_config`, `lychd.config.components.build_csrf_config`, `lychd.domain.altar.nexus.files.build_nexus_file_route`, `lychd.domain.altar.nexus.sandbox.execution.controllers.build_execution_route`, `lychd.domain.altar.nexus.sandbox.paths.controllers.build_paths_routes`, `lychd.server.plugins.build_plugins`
- reads: `lychd.__about__.__version__`, `lychd.domain.altar.nexus.security.NEXUS_SCHEMES`, `lychd.server.core.AppInit.execution`, `lychd.server.core.AppInit.paths`, `lychd.server.core.AppInit.settings`, `lychd.server.core.health`
- parameters: `app_config` (AppConfig)
- local variables: `operator_token`, `paths`, `settings`

### method `on_cli_init(self, cli: Group) -> None` · line 108

id: `lychd.server.core.AppInit.on_cli_init`

Register the shared LychD commands on Litestar's CLI.

- reads: `lychd.cli.commands.COMMANDS`, `lychd.cli.worker.worker_probe`
- parameters: `cli` (Group)
- local variables: `command`

## Call graph (internal only, first 60 edges)

```mermaid
flowchart LR
  n0["AppInit.__init__"] -->|writes| n1["server.core.AppInit.execution"]
  n0["AppInit.__init__"] -->|writes| n2["server.core.AppInit.paths"]
  n0["AppInit.__init__"] -->|writes| n3["server.core.AppInit.settings"]
  n4["AppInit.on_app_init"] -->|calls| n5["config.components.build_cors_config"]
  n4["AppInit.on_app_init"] -->|calls| n6["config.components.build_csrf_config"]
  n4["AppInit.on_app_init"] -->|instantiates| n7["config.execution.ExecutionSettings"]
  n4["AppInit.on_app_init"] -->|instantiates| n8["config.settings.LychdSettings"]
  n4["AppInit.on_app_init"] -->|calls| n9["domain.altar.nexus.files.build_nexus_file_route"]
  n4["AppInit.on_app_init"] -->|calls| n10["domain.altar.nexus.sandbox.execution.controllers.build_execution_route"]
  n4["AppInit.on_app_init"] -->|calls| n11["domain.altar.nexus.sandbox.paths.controllers.build_paths_routes"]
  n4["AppInit.on_app_init"] -->|calls| n12["server.plugins.build_plugins"]
```

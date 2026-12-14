# `lychd.domain.altar.nexus.sandbox.execution.controllers`

File: `src/backend/lychd/domain/altar/nexus/sandbox/execution/controllers.py` (65 lines) · group: source

> Register the Nexus Execution view without launching any commands.

## Imports

Internal: `lychd.config.commands`, `lychd.config.commands.COMMAND_CATALOG`, `lychd.config.execution`, `lychd.config.execution.ExecutionSettings`, `lychd.domain.altar.nexus.sandbox.execution.schemas`, `lychd.domain.altar.nexus.sandbox.execution.schemas.CommandView`, `lychd.domain.altar.nexus.sandbox.execution.schemas.ExecutionView`, `lychd.domain.altar.nexus.security`, `lychd.domain.altar.nexus.security.NEXUS_OPERATOR_SCHEME`, `lychd.domain.altar.nexus.security.require_bearer`, `lychd.system.processes`, `lychd.system.processes.native_process_supported`, `lychd.system.processes.resolve_system_executable`

External packages: `litestar`, `pydantic`, `typing`

Imported lazily (inside a function or `TYPE_CHECKING`): `litestar`, `pydantic`, `lychd.config.execution`, `lychd.config.execution.ExecutionSettings`

Imported by: `lychd.server.core`

## Symbols

### def `build_execution_route(settings: ExecutionSettings, token: SecretStr | None) -> HTTPRouteHandler` · line 21

id: `lychd.domain.altar.nexus.sandbox.execution.controllers.build_execution_route`

Report the execution configuration and support detected on the server.

- reads: `lychd.domain.altar.nexus.sandbox.execution.controllers.build_execution_route.execution`
- calls by: `lychd.server.core.AppInit.on_app_init`
- parameters: `settings` (ExecutionSettings), `token` (SecretStr | None)

### def `execution() -> ExecutionView` · line 41

id: `lychd.domain.altar.nexus.sandbox.execution.controllers.build_execution_route.execution`

Show configured execution settings and the local command catalog.

- decorated by: `litestar.get`
- instantiates: `lychd.domain.altar.nexus.sandbox.execution.schemas.CommandView`, `lychd.domain.altar.nexus.sandbox.execution.schemas.ExecutionView`
- calls: `lychd.config.commands.COMMAND_CATALOG`, `lychd.system.processes.native_process_supported`, `lychd.system.processes.resolve_system_executable`
- annotated as: `lychd.domain.altar.nexus.sandbox.execution.schemas.ExecutionView`
- reads by: `lychd.domain.altar.nexus.sandbox.execution.controllers.build_execution_route`
- local variables: `description`, `name`, `supported`

## Call graph (internal only, first 60 edges)

```mermaid
flowchart LR
  n0["build_execution_route.execution"] -->|calls| n1["config.commands.COMMAND_CATALOG"]
  n0["build_execution_route.execution"] -->|instantiates| n2["domain.altar.nexus.sandbox.execution.schemas.CommandView"]
  n0["build_execution_route.execution"] -->|instantiates| n3["domain.altar.nexus.sandbox.execution.schemas.ExecutionView"]
  n0["build_execution_route.execution"] -->|calls| n4["system.processes.native_process_supported"]
  n0["build_execution_route.execution"] -->|calls| n5["system.processes.resolve_system_executable"]
```

# `lychd.config.execution`

File: `src/backend/lychd/config/execution.py` (41 lines) · group: source

> Define ExecutionSettings for approved workload placement, confinement, and limits.

## Imports

Internal: `lychd.config.commands`, `lychd.config.commands.COMMAND_CATALOG`

External packages: `pydantic`, `typing`

Imported lazily (inside a function or `TYPE_CHECKING`): none

Imported by: `lychd.config.settings`, `lychd.domain.altar.nexus.sandbox.execution.controllers`, `lychd.domain.altar.nexus.sandbox.execution.schemas`, `lychd.domain.sandbox.execution.arguments`, `lychd.domain.sandbox.service`, `lychd.server.core`, `tests.integration.nexus.test_nexus_sandbox`, `tests.unit.domain.sandbox.test_execution`

## Symbols

### class `ExecutionSettings(BaseModel)` · line 13

id: `lychd.config.execution.ExecutionSettings`

The selected execution environment and approved command limits.

- inherits: `pydantic.BaseModel`
- calls: `pydantic.ConfigDict`, `pydantic.Field`
- reads by: `lychd.config.settings._SettingsValues`
- annotated as by: `lychd.config.settings._SettingsValues.execution`, `lychd.domain.altar.nexus.sandbox.execution.controllers.build_execution_route::settings`, `lychd.domain.sandbox.execution.arguments.check_command::settings`, `lychd.domain.sandbox.service.run_command::settings`, `lychd.server.core.AppInit.__init__::execution`, `tests.unit.domain.sandbox.test_execution.test_restricted_command_never_launches::settings`
- instantiates by: `lychd.server.core.AppInit.on_app_init`, `tests.integration.nexus.test_nexus_sandbox.test_sandbox_routes_report_settings_and_require_operator`, `tests.unit.domain.sandbox.test_execution.test_approved_native_command_receives_literal_arguments`

### field `model_config` · line 16

id: `lychd.config.execution.ExecutionSettings.model_config`


### field `mode: ExecutionMode` · line 18

id: `lychd.config.execution.ExecutionSettings.mode`

- reads by: `lychd.domain.sandbox.service.run_command`

### field `sandbox: Confinement` · line 19

id: `lychd.config.execution.ExecutionSettings.sandbox`

- reads by: `lychd.domain.sandbox.service.run_command`

### field `timeout_seconds: int` · line 20

id: `lychd.config.execution.ExecutionSettings.timeout_seconds`

- reads by: `lychd.domain.sandbox.service.run_command`

### field `max_output_bytes: int` · line 21

id: `lychd.config.execution.ExecutionSettings.max_output_bytes`

- reads by: `lychd.domain.sandbox.service.run_command`

### field `allowed_commands: tuple[str, ...]` · line 22

id: `lychd.config.execution.ExecutionSettings.allowed_commands`

- reads by: `lychd.domain.sandbox.execution.arguments.check_command`

### method `_known_commands(cls, value: tuple[str, ...]) -> tuple[str, ...]` · line 26

id: `lychd.config.execution.ExecutionSettings._known_commands`

Require every command to be in the trusted catalog.

- decorated by: `pydantic.field_validator`
- reads: `lychd.config.commands.COMMAND_CATALOG`
- parameters: `value` (tuple[str, ...])
- local variables: `msg`, `unknown`

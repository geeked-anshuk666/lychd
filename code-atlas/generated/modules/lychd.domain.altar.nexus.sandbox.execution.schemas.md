# `lychd.domain.altar.nexus.sandbox.execution.schemas`

File: `src/backend/lychd/domain/altar/nexus/sandbox/execution/schemas.py` (28 lines) · group: source

> Describe Nexus Execution settings and locally detected command availability.

## Imports

Internal: `lychd.config.execution`

External packages: `dataclasses`, `typing`

Imported lazily (inside a function or `TYPE_CHECKING`): none

Imported by: `lychd.domain.altar.nexus.sandbox.execution.controllers`

## Symbols

### class `CommandView` · line 10

id: `lychd.domain.altar.nexus.sandbox.execution.schemas.CommandView`

Catalog command with its configured approval and local availability.

- decorated by: `dataclasses.dataclass`
- instantiates by: `lychd.domain.altar.nexus.sandbox.execution.controllers.build_execution_route.execution`
- reads by: `lychd.domain.altar.nexus.sandbox.execution.schemas.ExecutionView`

### field `name: str` · line 13

id: `lychd.domain.altar.nexus.sandbox.execution.schemas.CommandView.name`


### field `description: str` · line 14

id: `lychd.domain.altar.nexus.sandbox.execution.schemas.CommandView.description`


### field `allowed: bool` · line 15

id: `lychd.domain.altar.nexus.sandbox.execution.schemas.CommandView.allowed`


### field `available: bool` · line 16

id: `lychd.domain.altar.nexus.sandbox.execution.schemas.CommandView.available`


### class `ExecutionView` · line 20

id: `lychd.domain.altar.nexus.sandbox.execution.schemas.ExecutionView`

Execution settings and the launcher status available without starting a job.

- decorated by: `dataclasses.dataclass`
- reads: `lychd.config.execution.Confinement`, `lychd.config.execution.ExecutionMode`, `typing.Literal`, `lychd.domain.altar.nexus.sandbox.execution.schemas.CommandView`
- annotated as by: `lychd.domain.altar.nexus.sandbox.execution.controllers.build_execution_route.execution`
- instantiates by: `lychd.domain.altar.nexus.sandbox.execution.controllers.build_execution_route.execution`

### field `mode: ExecutionMode` · line 23

id: `lychd.domain.altar.nexus.sandbox.execution.schemas.ExecutionView.mode`


### field `sandbox: Confinement` · line 24

id: `lychd.domain.altar.nexus.sandbox.execution.schemas.ExecutionView.sandbox`


### field `launcher: Literal['unavailable', 'unverified']` · line 25

id: `lychd.domain.altar.nexus.sandbox.execution.schemas.ExecutionView.launcher`


### field `timeout_seconds: int` · line 26

id: `lychd.domain.altar.nexus.sandbox.execution.schemas.ExecutionView.timeout_seconds`


### field `max_output_bytes: int` · line 27

id: `lychd.domain.altar.nexus.sandbox.execution.schemas.ExecutionView.max_output_bytes`


### field `commands: tuple[CommandView, ...]` · line 28

id: `lychd.domain.altar.nexus.sandbox.execution.schemas.ExecutionView.commands`


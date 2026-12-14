# `lychd.config.commands`

File: `src/backend/lychd/config/commands.py` (10 lines) · group: source

> List the trusted native programs that Settings and Vessel can select.

## Imports

Internal: none

External packages: `typing`

Imported lazily (inside a function or `TYPE_CHECKING`): none

Imported by: `lychd.config.execution`, `lychd.domain.altar.nexus.sandbox.execution.controllers`

## Symbols

### variable `COMMAND_CATALOG: Final` · line 6

id: `lychd.config.commands.COMMAND_CATALOG`

- reads by: `lychd.config.execution.ExecutionSettings._known_commands`
- calls by: `lychd.domain.altar.nexus.sandbox.execution.controllers.build_execution_route.execution`

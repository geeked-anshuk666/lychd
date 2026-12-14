# `lychd.domain.sandbox.execution.arguments`

File: `src/backend/lychd/domain/sandbox/execution/arguments.py` (33 lines) · group: source

> Use check_command to accept only approved, fixed-purpose commands and arguments.

## Imports

Internal: `lychd.config.execution`, `lychd.config.execution.ExecutionSettings`

External packages: `collections`

Imported lazily (inside a function or `TYPE_CHECKING`): none

Imported by: `lychd.domain.sandbox.service`, `tests.unit.domain.sandbox.test_execution`

## Symbols

### class `CommandDeniedError(PermissionError)` · line 8

id: `lychd.domain.sandbox.execution.arguments.CommandDeniedError`

The command or its arguments fall outside the approved profile.

- instantiates by: `lychd.domain.sandbox.execution.arguments.check_command`, `lychd.domain.sandbox.service.run_command`
- reads by: `tests.unit.domain.sandbox.test_execution.test_restricted_command_never_launches`

### def `check_command(settings: ExecutionSettings, argv: Sequence[str]) -> tuple[str, ...]` · line 12

id: `lychd.domain.sandbox.execution.arguments.check_command`

Validate arguments for a trusted command that only returns output.

- instantiates: `lychd.domain.sandbox.execution.arguments.CommandDeniedError`
- reads: `lychd.config.execution.ExecutionSettings.allowed_commands`
- calls by: `lychd.domain.sandbox.service.run_command`
- parameters: `argv` (Sequence[str]), `settings` (ExecutionSettings)
- local variables: `arg`, `command`, `msg`

## Call graph (internal only, first 60 edges)

```mermaid
flowchart LR
  n0["check_command"] -->|instantiates| n1["domain.sandbox.execution.arguments.CommandDeniedError"]
```

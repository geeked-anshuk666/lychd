# `lychd.domain.sandbox.service`

File: `src/backend/lychd/domain/sandbox/service.py` (51 lines) · group: source

> Run an approved native command through Vessel Restrictions and the system launcher.

## Imports

Internal: `lychd.config.execution`, `lychd.config.execution.ExecutionSettings`, `lychd.domain.sandbox.execution.arguments`, `lychd.domain.sandbox.execution.arguments.CommandDeniedError`, `lychd.domain.sandbox.execution.arguments.check_command`, `lychd.domain.sandbox.paths.guard`, `lychd.domain.sandbox.paths.guard.check_access`, `lychd.domain.sandbox.paths.policy`, `lychd.domain.sandbox.paths.policy.AccessPolicy`, `lychd.system.processes`, `lychd.system.processes.ProcessOutput`, `lychd.system.processes.native_process_supported`, `lychd.system.processes.resolve_system_executable`, `lychd.system.processes.run_process`

External packages: `collections`, `pathlib`

Imported lazily (inside a function or `TYPE_CHECKING`): none

Imported by: `tests.unit.domain.sandbox.test_execution`

## Symbols

### def `run_command(policy: AccessPolicy, settings: ExecutionSettings, argv: Sequence[str], *, cwd: Path) -> ProcessOutput` · line 13

id: `lychd.domain.sandbox.service.run_command`

Run a trusted catalog program under an approved native profile.

- instantiates: `lychd.domain.sandbox.execution.arguments.CommandDeniedError`
- calls: `lychd.domain.sandbox.execution.arguments.check_command`, `lychd.domain.sandbox.paths.guard.check_access`, `lychd.system.processes.native_process_supported`, `lychd.system.processes.resolve_system_executable`, `lychd.system.processes.run_process`
- reads: `lychd.config.execution.ExecutionSettings.max_output_bytes`, `lychd.config.execution.ExecutionSettings.mode`, `lychd.config.execution.ExecutionSettings.sandbox`, `lychd.config.execution.ExecutionSettings.timeout_seconds`
- annotated as: `lychd.system.processes.ProcessOutput`
- calls by: `tests.unit.domain.sandbox.test_execution.test_approved_native_command_receives_literal_arguments`, `tests.unit.domain.sandbox.test_execution.test_restricted_command_never_launches`
- parameters: `argv` (Sequence[str]), `cwd` (Path), `policy` (AccessPolicy), `settings` (ExecutionSettings)
- local variables: `command`, `executable`, `msg`, `workdir`

## Call graph (internal only, first 60 edges)

```mermaid
flowchart LR
  n0["run_command"] -->|instantiates| n1["domain.sandbox.execution.arguments.CommandDeniedError"]
  n0["run_command"] -->|calls| n2["domain.sandbox.execution.arguments.check_command"]
  n0["run_command"] -->|calls| n3["domain.sandbox.paths.guard.check_access"]
  n0["run_command"] -->|calls| n4["system.processes.native_process_supported"]
  n0["run_command"] -->|calls| n5["system.processes.resolve_system_executable"]
  n0["run_command"] -->|calls| n6["system.processes.run_process"]
```

# `tests.unit.domain.sandbox.test_execution`

File: `src/backend/tests/unit/domain/sandbox/test_execution.py` (58 lines) · group: test

> Verify early denial at the boundary between approved jobs and the launcher.

## Imports

Internal: `lychd.config.execution`, `lychd.config.execution.ExecutionSettings`, `lychd.domain.sandbox`, `lychd.domain.sandbox.execution.arguments`, `lychd.domain.sandbox.execution.arguments.CommandDeniedError`, `lychd.domain.sandbox.paths.policy`, `lychd.domain.sandbox.paths.policy.AccessPolicy`, `lychd.domain.sandbox.paths.policy.AccessRoot`, `lychd.domain.sandbox.service`, `lychd.system.processes`, `lychd.system.processes.native_process_supported`

External packages: `pathlib`, `pytest`, `typing`, `unittest`

Imported lazily (inside a function or `TYPE_CHECKING`): `pathlib`, `unittest`

Imported by: nobody

## Symbols

### def `test_restricted_command_never_launches(tmp_path: Path, settings: ExecutionSettings, argv: tuple[str, ...]) -> None` · line 30

id: `tests.unit.domain.sandbox.test_execution.test_restricted_command_never_launches`

Refuse unapproved arguments, commands, and launch environments before any process starts.

- decorated by: `pytest.mark.parametrize`, `pytest.mark.unit`
- instantiates: `lychd.domain.sandbox.paths.policy.AccessPolicy`
- calls: `pytest.raises`, `unittest.mock.patch.object`, `lychd.domain.sandbox.service.run_command`
- reads: `unittest.mock.Mock`, `lychd.domain.sandbox.execution.arguments.CommandDeniedError`
- parameters: `argv` (tuple[str, ...]), `settings` (ExecutionSettings), `tmp_path` (Path)
- local variables: `launcher`

### def `test_approved_native_command_receives_literal_arguments(tmp_path: Path) -> None` · line 48

id: `tests.unit.domain.sandbox.test_execution.test_approved_native_command_receives_literal_arguments`

Run an approved command through the actual launcher with its arguments intact.

- decorated by: `pytest.mark.integration`, `pytest.mark.skipif`
- instantiates: `lychd.config.execution.ExecutionSettings`, `lychd.domain.sandbox.paths.policy.AccessPolicy`, `lychd.domain.sandbox.paths.policy.AccessRoot`
- calls: `lychd.domain.sandbox.service.run_command`
- parameters: `tmp_path` (Path)
- local variables: `execution`, `output`, `profile`

## Call graph (internal only, first 60 edges)

```mermaid
flowchart LR
  n0["test_restricted_command_never_launches"] -->|instantiates| n1["domain.sandbox.paths.policy.AccessPolicy"]
  n0["test_restricted_command_never_launches"] -->|calls| n2["domain.sandbox.service.run_command"]
  n3["test_approved_native_command_receives_literal_arguments"] -->|instantiates| n4["config.execution.ExecutionSettings"]
  n3["test_approved_native_command_receives_literal_arguments"] -->|instantiates| n1["domain.sandbox.paths.policy.AccessPolicy"]
  n3["test_approved_native_command_receives_literal_arguments"] -->|instantiates| n5["domain.sandbox.paths.policy.AccessRoot"]
  n3["test_approved_native_command_receives_literal_arguments"] -->|calls| n2["domain.sandbox.service.run_command"]
```

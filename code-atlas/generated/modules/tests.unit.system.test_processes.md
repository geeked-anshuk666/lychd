# `tests.unit.system.test_processes`

File: `src/backend/tests/unit/system/test_processes.py` (108 lines) · group: test

> Verify native catalog launch, output bounds, and process-group cleanup.

## Imports

Internal: `lychd.system.processes`, `lychd.system.processes.native_process_supported`, `lychd.system.processes.resolve_system_executable`, `lychd.system.processes.run_process`

External packages: `pathlib`, `pytest`, `sys`, `unittest`

Imported lazily (inside a function or `TYPE_CHECKING`): none

Imported by: nobody

## Symbols

### variable `pytestmark` · line 11

id: `tests.unit.system.test_processes.pytestmark`


### variable `requires_native` · line 12

id: `tests.unit.system.test_processes.requires_native`

- decorated by by: `tests.unit.system.test_processes.test_captures_exit_status_and_bounds_each_stream`, `tests.unit.system.test_processes.test_stops_descendant_after_leader_exits_or_times_out`, `tests.unit.system.test_processes.test_system_executable_ignores_path_override`

### def `test_system_executable_ignores_path_override(monkeypatch: pytest.MonkeyPatch, tmp_path: Path) -> None` · line 16

id: `tests.unit.system.test_processes.test_system_executable_ignores_path_override`

Resolve catalog executables through OS directories when the caller's PATH is overridden.

- decorated by: `tests.unit.system.test_processes.requires_native`
- calls: `lychd.system.processes.resolve_system_executable`
- parameters: `monkeypatch` (pytest.MonkeyPatch), `tmp_path` (Path)
- local variables: `executable`

### def `test_captures_exit_status_and_bounds_each_stream(tmp_path: Path) -> None` · line 33

id: `tests.unit.system.test_processes.test_captures_exit_status_and_bounds_each_stream`

Keep the prefix of each stream while draining output larger than the pipe buffers.

- decorated by: `tests.unit.system.test_processes.requires_native`
- calls: `lychd.system.processes.run_process`
- reads: `sys.executable`
- parameters: `tmp_path` (Path)
- local variables: `output`, `script`

### def `test_stops_descendant_after_leader_exits_or_times_out(tmp_path: Path, *, leader_waits: bool) -> None` · line 62

id: `tests.unit.system.test_processes.test_stops_descendant_after_leader_exits_or_times_out`

Verify group cleanup both after a natural leader exit and on a timeout.

- decorated by: `pytest.mark.parametrize`, `tests.unit.system.test_processes.requires_native`
- calls: `pathlib.Path`, `lychd.system.processes.run_process`
- reads: `sys.executable`
- parameters: `leader_waits` (bool), `tmp_path` (Path)
- local variables: `child_status`, `output`, `script`, `status`

### def `test_unavailable_platform_does_not_launch(tmp_path: Path) -> None` · line 95

id: `tests.unit.system.test_processes.test_unavailable_platform_does_not_launch`

Reject the launch before spawning when the process group cannot be managed.

- calls: `pytest.raises`, `unittest.mock.patch`, `lychd.system.processes.run_process`
- reads: `sys.executable`
- parameters: `tmp_path` (Path)
- local variables: `launch`

## Call graph (internal only, first 60 edges)

```mermaid
flowchart LR
  n0["test_system_executable_ignores_path_override"] -->|calls| n1["system.processes.resolve_system_executable"]
  n2["test_captures_exit_status_and_bounds_each_stream"] -->|calls| n3["system.processes.run_process"]
  n4["test_stops_descendant_after_leader_exits_or_times_out"] -->|calls| n3["system.processes.run_process"]
  n5["test_unavailable_platform_does_not_launch"] -->|calls| n3["system.processes.run_process"]
```

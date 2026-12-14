# `lychd.system.processes`

File: `src/backend/lychd/system/processes.py` (262 lines) · group: source

> Run finite native catalog jobs with bounded output and Linux process-group cleanup.

## Imports

Internal: none

External packages: `collections`, `dataclasses`, `math`, `os`, `pathlib`, `selectors`, `shutil`, `signal`, `subprocess`, `sys`, `time`, `typing`

Imported lazily (inside a function or `TYPE_CHECKING`): none

Imported by: `lychd.domain.altar.nexus.sandbox.execution.controllers`, `lychd.domain.sandbox.service`, `tests.unit.domain.sandbox.test_execution`, `tests.unit.system.test_processes`

## Symbols

### variable `_POLL_INTERVAL_SECONDS: Final` · line 21

id: `lychd.system.processes._POLL_INTERVAL_SECONDS`

- reads by: `lychd.system.processes._stop_group`, `lychd.system.processes.run_process`

### variable `_STOP_TIMEOUT_SECONDS: Final` · line 22

id: `lychd.system.processes._STOP_TIMEOUT_SECONDS`

- reads by: `lychd.system.processes._stop_group`

### variable `_READ_SIZE: Final` · line 23

id: `lychd.system.processes._READ_SIZE`

- reads by: `lychd.system.processes._collect_output`

### variable `_PROC: Final` · line 24

id: `lychd.system.processes._PROC`

- calls by: `lychd.system.processes._group_running`
- reads by: `lychd.system.processes.native_process_supported`

### variable `_UNSUPPORTED: Final` · line 25

id: `lychd.system.processes._UNSUPPORTED`

- reads by: `lychd.system.processes._leader_exited`, `lychd.system.processes._stop_group`, `lychd.system.processes.run_process`

### class `ProcessOutput` · line 29

id: `lychd.system.processes.ProcessOutput`

Exit status and bounded UTF-8 output for a completed native job.

- decorated by: `dataclasses.dataclass`
- annotated as by: `lychd.domain.sandbox.service.run_command`, `lychd.system.processes.run_process`
- instantiates by: `lychd.system.processes.run_process`

### field `exit_code: int` · line 32

id: `lychd.system.processes.ProcessOutput.exit_code`


### field `stdout: str` · line 33

id: `lychd.system.processes.ProcessOutput.stdout`


### field `stderr: str` · line 34

id: `lychd.system.processes.ProcessOutput.stderr`


### field `timed_out: bool` · line 35

id: `lychd.system.processes.ProcessOutput.timed_out`


### field `truncated: bool` · line 36

id: `lychd.system.processes.ProcessOutput.truncated`


### field `duration_seconds: float` · line 37

id: `lychd.system.processes.ProcessOutput.duration_seconds`


### def `native_process_supported() -> bool` · line 40

id: `lychd.system.processes.native_process_supported`

Check whether the Linux process-group launcher is available.

- calls: `os.getpid`, `pathlib.Path`, `signal.getsignal`
- reads: `signal.SIGCHLD`, `signal.SIG_DFL`, `sys.platform`, `lychd.system.processes._PROC`
- calls by: `lychd.domain.altar.nexus.sandbox.execution.controllers.build_execution_route.execution`, `lychd.domain.sandbox.service.run_command`, `lychd.system.processes.resolve_system_executable`, `lychd.system.processes.run_process`, `tests.unit.system.test_processes`

### def `resolve_system_executable(name: str) -> Path | None` · line 55

id: `lychd.system.processes.resolve_system_executable`

Find a catalog executable through the operating system's default search directories.

- calls: `pathlib.Path`, `shutil.which`, `lychd.system.processes.native_process_supported`
- reads: `os.defpath`
- calls by: `lychd.domain.altar.nexus.sandbox.execution.controllers.build_execution_route.execution`, `lychd.domain.sandbox.service.run_command`, `tests.unit.system.test_processes.test_system_executable_ignores_path_override`
- parameters: `name` (str)
- local variables: `executable`

### def `_leader_exited(pid: int) -> bool` · line 71

id: `lychd.system.processes._leader_exited`

Read the exit status without releasing ownership of the process group ID.

- calls: `os.waitid`
- reads: `os.P_PID`, `os.WEXITED`, `os.WNOHANG`, `os.WNOWAIT`, `sys.platform`, `lychd.system.processes._UNSUPPORTED`
- calls by: `lychd.system.processes._stop_group`, `lychd.system.processes.run_process`
- parameters: `pid` (int)

### def `_group_running(group_id: int) -> bool` · line 89

id: `lychd.system.processes._group_running`

Find any live process in the job's group using Linux process status.

- calls: `lychd.system.processes._PROC`
- calls by: `lychd.system.processes._stop_group`
- parameters: `group_id` (int)
- local variables: `_`, `entry`, `group`, `record`, `state`

### def `_stop_group(process: subprocess.Popen[bytes]) -> None` · line 116

id: `lychd.system.processes._stop_group`

Stop the group and reap its leader within a separate cleanup budget.

- calls: `os.killpg`, `time.monotonic`, `time.sleep`, `lychd.system.processes._group_running`, `lychd.system.processes._leader_exited`
- reads: `signal.SIGKILL`, `sys.platform`, `lychd.system.processes._POLL_INTERVAL_SECONDS`, `lychd.system.processes._STOP_TIMEOUT_SECONDS`, `lychd.system.processes._UNSUPPORTED`
- calls by: `lychd.system.processes.run_process`
- parameters: `process` (subprocess.Popen[bytes])
- local variables: `deadline`, `msg`

### def `_collect_output(selector: selectors.BaseSelector, output: dict[int, bytearray], max_output_bytes: int, wait_seconds: float) -> bool` · line 148

id: `lychd.system.processes._collect_output`

Drain ready output while retaining only the configured bytes per stream.

- calls: `os.read`, `time.monotonic`
- reads: `lychd.system.processes._READ_SIZE`
- calls by: `lychd.system.processes.run_process`
- parameters: `max_output_bytes` (int), `output` (dict[int, bytearray]), `selector` (selectors.BaseSelector), `wait_seconds` (float)
- local variables: `_`, `available_bytes`, `chunk`, `deadline`, `key`, `ready`, `remaining_seconds`, `truncated`

### def `run_process(command: Sequence[str], *, cwd: Path, env: Mapping[str, str], timeout_seconds: float, max_output_bytes: int) -> ProcessOutput` · line 182

id: `lychd.system.processes.run_process`

Run a trusted catalog command directly and terminate its group before returning.

- instantiates: `lychd.system.processes.ProcessOutput`
- calls: `math.isfinite`, `os.set_blocking`, `pathlib.Path`, `selectors.DefaultSelector`, `subprocess.Popen`, `time.monotonic`, `typing.cast`, `lychd.system.processes._collect_output`, `lychd.system.processes._leader_exited`, `lychd.system.processes._stop_group`, `lychd.system.processes.native_process_supported`
- reads: `selectors.EVENT_READ`, `subprocess.DEVNULL`, `subprocess.PIPE`, `lychd.system.processes._POLL_INTERVAL_SECONDS`, `lychd.system.processes._UNSUPPORTED`
- annotated as: `lychd.system.processes.ProcessOutput`
- calls by: `lychd.domain.sandbox.service.run_command`, `tests.unit.system.test_processes.test_captures_exit_status_and_bounds_each_stream`, `tests.unit.system.test_processes.test_stops_descendant_after_leader_exits_or_times_out`, `tests.unit.system.test_processes.test_unavailable_platform_does_not_launch`
- parameters: `command` (Sequence[str]), `cwd` (Path), `env` (Mapping[str, str]), `max_output_bytes` (int), `timeout_seconds` (float)
- local variables: `deadline`, `delay`, `descriptor`, `msg`, `output`, `process`, `remaining`, `selector`, `start`, `stderr`, `stdout`, `timed_out`, `truncated`

## Call graph (internal only, first 60 edges)

```mermaid
flowchart LR
  n0["resolve_system_executable"] -->|calls| n1["system.processes.native_process_supported"]
  n2["_group_running"] -->|calls| n3["system.processes._PROC"]
  n4["_stop_group"] -->|calls| n2["system.processes._group_running"]
  n4["_stop_group"] -->|calls| n5["system.processes._leader_exited"]
  n6["run_process"] -->|instantiates| n7["system.processes.ProcessOutput"]
  n6["run_process"] -->|calls| n8["system.processes._collect_output"]
  n6["run_process"] -->|calls| n5["system.processes._leader_exited"]
  n6["run_process"] -->|calls| n4["system.processes._stop_group"]
  n6["run_process"] -->|calls| n1["system.processes.native_process_supported"]
```

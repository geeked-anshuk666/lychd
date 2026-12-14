# `lychd.system.file_preview`

File: `src/backend/lychd/system/file_preview.py` (85 lines) · group: source

> Read a bounded UTF-8 preview through a file descriptor verified against the approved roots.

## Imports

Internal: `lychd.system.windows.file_handle`, `lychd.system.windows.file_handle.opened_path`

External packages: `fcntl`, `os`, `pathlib`, `stat`, `sys`, `typing`

Imported lazily (inside a function or `TYPE_CHECKING`): `fcntl`, `lychd.system.windows.file_handle`, `lychd.system.windows.file_handle.opened_path`

Imported by: `lychd.domain.altar.nexus.files`, `tests.integration.nexus.test_files`, `tests.unit.system.test_file_preview`

## Symbols

### variable `PREVIEW_LIMIT: Final` · line 9

id: `lychd.system.file_preview.PREVIEW_LIMIT`

- reads by: `lychd.system.file_preview.read_preview`, `tests.integration.nexus.test_files.test_preview_response_limits`

### def `_under_root(path: Path, roots: dict[Path, Path]) -> bool` · line 12

id: `lychd.system.file_preview._under_root`

Compare OS-normalized path components, preserving case on case-sensitive Windows directories.

- calls by: `lychd.system.file_preview.read_preview`
- parameters: `path` (Path), `roots` (dict[Path, Path])
- local variables: `root`

### def `_opened_path(fd: int) -> Path` · line 25

id: `lychd.system.file_preview._opened_path`

Ask the operating system which file was actually opened.

- calls: `fcntl.fcntl`, `os.fsdecode`, `pathlib.Path`, `lychd.system.windows.file_handle.opened_path`
- reads: `fcntl.F_GETPATH`, `sys.platform`
- calls by: `lychd.system.file_preview.read_preview`
- parameters: `fd` (int)

### def `read_preview(path: Path, roots: dict[Path, Path]) -> str` · line 49

id: `lychd.system.file_preview.read_preview`

Read an entire regular text file under an approved absolute directory.

- calls: `os.fstat`, `os.open`, `os.path.isreserved`, `stat.S_ISREG`, `lychd.system.file_preview._opened_path`, `lychd.system.file_preview._under_root`
- reads: `os`, `sys.platform`, `lychd.system.file_preview.PREVIEW_LIMIT`
- calls by: `lychd.domain.altar.nexus.files.build_nexus_file_route.read_file`, `tests.unit.system.test_file_preview.test_verifies_open_descriptor`
- parameters: `path` (Path), `roots` (dict[Path, Path])
- local variables: `data`, `fd`, `file`, `info`, `nonblocking`, `part`, `root`, `target`

## Call graph (internal only, first 60 edges)

```mermaid
flowchart LR
  n0["_opened_path"] -->|calls| n1["system.windows.file_handle.opened_path"]
  n2["read_preview"] -->|calls| n0["system.file_preview._opened_path"]
  n2["read_preview"] -->|calls| n3["system.file_preview._under_root"]
```

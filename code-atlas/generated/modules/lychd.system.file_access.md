# `lychd.system.file_access`

File: `src/backend/lychd/system/file_access.py` (147 lines) · group: source

> Read and replace approved regular files using host directory descriptors.

## Imports

Internal: none

External packages: `collections`, `contextlib`, `os`, `pathlib`, `secrets`, `stat`

Imported lazily (inside a function or `TYPE_CHECKING`): none

Imported by: `lychd.domain.sandbox.paths.files`

## Symbols

### def `_open_parent(path: Path) -> Generator[int]` · line 15

id: `lychd.system.file_access._open_parent`

Walk to a canonical parent without following symlinks introduced during traversal.

- decorated by: `contextlib.contextmanager`
- calls: `contextlib.ExitStack`, `os.open`
- reads: `os`, `os.O_DIRECTORY`, `os.O_NOFOLLOW`, `os.O_RDONLY`, `os.close`, `os.open`, `os.supports_dir_fd`
- calls by: `lychd.system.file_access.read_regular_file`, `lychd.system.file_access.replace_regular_file`
- parameters: `path` (Path)
- local variables: `component`, `flag`, `flags`, `msg`, `parent`, `stack`

### def `_require_regular_file(info: os.stat_result, path: Path) -> None` · line 48

id: `lychd.system.file_access._require_regular_file`

Reject non-regular files and file identities shared by multiple directory entries.

- calls: `stat.S_ISDIR`, `stat.S_ISREG`
- calls by: `lychd.system.file_access.read_regular_file`, `lychd.system.file_access.replace_regular_file`
- parameters: `info` (os.stat_result), `path` (Path)
- local variables: `msg`

### def `_require_same_parent(parent: int, path: Path) -> None` · line 66

id: `lychd.system.file_access._require_same_parent`

Verify the opened parent still corresponds to the approved filesystem location.

- calls: `os.fstat`, `os.path.samestat`
- calls by: `lychd.system.file_access.read_regular_file`, `lychd.system.file_access.replace_regular_file`
- parameters: `parent` (int), `path` (Path)
- local variables: `msg`

### def `read_regular_file(path: Path, size: int) -> bytes` · line 82

id: `lychd.system.file_access.read_regular_file`

Read a bounded number of bytes from a canonical absolute file path.

- calls: `os.fdopen`, `os.fstat`, `os.open`, `os.path.samestat`, `os.stat`, `lychd.system.file_access._open_parent`, `lychd.system.file_access._require_regular_file`, `lychd.system.file_access._require_same_parent`
- reads: `os`, `os.O_NOFOLLOW`, `os.O_NONBLOCK`, `os.O_RDONLY`, `os.stat`, `os.supports_follow_symlinks`
- calls by: `lychd.domain.sandbox.paths.files.read_file`
- parameters: `path` (Path), `size` (int)
- local variables: `fd`, `file`, `initial`, `msg`, `opened`, `parent`

### def `replace_regular_file(path: Path, data: bytes) -> None` · line 118

id: `lychd.system.file_access.replace_regular_file`

Atomically create or replace a file with a private regular file in the existing parent.

- calls: `contextlib.suppress`, `os.fdopen`, `os.open`, `os.rename`, `os.stat`, `os.unlink`, `secrets.token_hex`, `lychd.system.file_access._open_parent`, `lychd.system.file_access._require_regular_file`, `lychd.system.file_access._require_same_parent`
- reads: `os.O_CREAT`, `os.O_EXCL`, `os.O_NOFOLLOW`, `os.O_WRONLY`, `os.rename`, `os.stat`, `os.supports_dir_fd`, `os.supports_follow_symlinks`, `os.unlink`
- calls by: `lychd.domain.sandbox.paths.files.write_file`
- parameters: `data` (bytes), `path` (Path)
- local variables: `fd`, `file`, `msg`, `parent`, `required`, `temp`

## Call graph (internal only, first 60 edges)

```mermaid
flowchart LR
  n0["read_regular_file"] -->|calls| n1["system.file_access._open_parent"]
  n0["read_regular_file"] -->|calls| n2["system.file_access._require_regular_file"]
  n0["read_regular_file"] -->|calls| n3["system.file_access._require_same_parent"]
  n4["replace_regular_file"] -->|calls| n1["system.file_access._open_parent"]
  n4["replace_regular_file"] -->|calls| n2["system.file_access._require_regular_file"]
  n4["replace_regular_file"] -->|calls| n3["system.file_access._require_same_parent"]
```

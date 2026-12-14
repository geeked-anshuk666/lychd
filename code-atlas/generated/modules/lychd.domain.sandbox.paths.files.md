# `lychd.domain.sandbox.paths.files`

File: `src/backend/lychd/domain/sandbox/paths/files.py` (65 lines) · group: source

> Read and replace text files permitted by a workload's approved path policy.

## Imports

Internal: `lychd.domain.sandbox.paths.guard`, `lychd.domain.sandbox.paths.guard.check_access`, `lychd.domain.sandbox.paths.policy`, `lychd.domain.sandbox.paths.policy.AccessPolicy`, `lychd.system.file_access`, `lychd.system.file_access.read_regular_file`, `lychd.system.file_access.replace_regular_file`

External packages: `dataclasses`, `pathlib`

Imported lazily (inside a function or `TYPE_CHECKING`): none

Imported by: `tests.integration.domain.sandbox.paths.test_sandbox_files`

## Symbols

### class `FileText` · line 12

id: `lychd.domain.sandbox.paths.files.FileText`

The approved path, bounded UTF-8 content, and whether bytes were omitted.

- decorated by: `dataclasses.dataclass`
- reads: `pathlib.Path`
- annotated as by: `lychd.domain.sandbox.paths.files.read_file`
- instantiates by: `lychd.domain.sandbox.paths.files.read_file`, `tests.integration.domain.sandbox.paths.test_sandbox_files.test_read_write_and_replace`

### field `path: Path` · line 15

id: `lychd.domain.sandbox.paths.files.FileText.path`


### field `text: str` · line 16

id: `lychd.domain.sandbox.paths.files.FileText.text`


### field `truncated: bool` · line 17

id: `lychd.domain.sandbox.paths.files.FileText.truncated`


### def `read_file(policy: AccessPolicy, path: Path | str, *, max_bytes: int, cwd: Path | None=None) -> FileText` · line 20

id: `lychd.domain.sandbox.paths.files.read_file`

Read at most the requested number of bytes from an approved regular file.

- instantiates: `lychd.domain.sandbox.paths.files.FileText`
- calls: `lychd.domain.sandbox.paths.guard.check_access`, `lychd.system.file_access.read_regular_file`
- annotated as: `lychd.domain.sandbox.paths.files.FileText`
- calls by: `tests.integration.domain.sandbox.paths.test_sandbox_files.test_read_write_and_replace`
- parameters: `cwd` (Path | None), `max_bytes` (int), `path` (Path | str), `policy` (AccessPolicy)
- local variables: `data`, `msg`, `target`

### def `write_file(policy: AccessPolicy, path: Path | str, content: str, *, cwd: Path | None=None) -> Path` · line 47

id: `lychd.domain.sandbox.paths.files.write_file`

Create or replace an approved regular file with UTF-8 content in an existing directory.

- calls: `lychd.domain.sandbox.paths.guard.check_access`, `lychd.system.file_access.replace_regular_file`
- calls by: `tests.integration.domain.sandbox.paths.test_sandbox_files.test_read_write_and_replace`, `tests.integration.domain.sandbox.paths.test_sandbox_files.test_write_requires_an_existing_writable_parent`
- parameters: `content` (str), `cwd` (Path | None), `path` (Path | str), `policy` (AccessPolicy)
- local variables: `target`

## Call graph (internal only, first 60 edges)

```mermaid
flowchart LR
  n0["read_file"] -->|instantiates| n1["domain.sandbox.paths.files.FileText"]
  n0["read_file"] -->|calls| n2["domain.sandbox.paths.guard.check_access"]
  n0["read_file"] -->|calls| n3["system.file_access.read_regular_file"]
  n4["write_file"] -->|calls| n2["domain.sandbox.paths.guard.check_access"]
  n4["write_file"] -->|calls| n5["system.file_access.replace_regular_file"]
```

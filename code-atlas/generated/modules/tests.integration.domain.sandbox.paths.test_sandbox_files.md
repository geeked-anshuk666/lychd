# `tests.integration.domain.sandbox.paths.test_sandbox_files`

File: `src/backend/tests/integration/domain/sandbox/paths/test_sandbox_files.py` (53 lines) · group: test

> Exercise approved text I/O through the host descriptor adapter.

## Imports

Internal: `lychd.domain.sandbox.paths.files`, `lychd.domain.sandbox.paths.files.FileText`, `lychd.domain.sandbox.paths.files.read_file`, `lychd.domain.sandbox.paths.files.write_file`, `lychd.domain.sandbox.paths.guard`, `lychd.domain.sandbox.paths.guard.AccessDeniedError`, `lychd.domain.sandbox.paths.policy`, `lychd.domain.sandbox.paths.policy.AccessPolicy`, `lychd.domain.sandbox.paths.policy.AccessRoot`

External packages: `os`, `pathlib`, `pytest`

Imported lazily (inside a function or `TYPE_CHECKING`): none

Imported by: nobody

## Symbols

### variable `pytestmark` · line 12

id: `tests.integration.domain.sandbox.paths.test_sandbox_files.pytestmark`


### def `test_read_write_and_replace(tmp_path: Path) -> None` · line 18

id: `tests.integration.domain.sandbox.paths.test_sandbox_files.test_read_write_and_replace`

Create, read and replace a UTF-8 file through an explicitly writable profile.

- instantiates: `lychd.domain.sandbox.paths.files.FileText`, `lychd.domain.sandbox.paths.policy.AccessPolicy`, `lychd.domain.sandbox.paths.policy.AccessRoot`
- calls: `lychd.domain.sandbox.paths.files.read_file`, `lychd.domain.sandbox.paths.files.write_file`
- parameters: `tmp_path` (Path)
- local variables: `policy`, `target`

### def `test_write_requires_an_existing_writable_parent(tmp_path: Path) -> None` · line 36

id: `tests.integration.domain.sandbox.paths.test_sandbox_files.test_write_requires_an_existing_writable_parent`

Leave unrelated filesystem state unchanged when a write cannot proceed.

- instantiates: `lychd.domain.sandbox.paths.policy.AccessPolicy`, `lychd.domain.sandbox.paths.policy.AccessRoot`
- calls: `pytest.raises`, `lychd.domain.sandbox.paths.files.write_file`
- reads: `lychd.domain.sandbox.paths.guard.AccessDeniedError`
- parameters: `tmp_path` (Path)
- local variables: `readonly`, `target`, `writable`

## Call graph (internal only, first 60 edges)

```mermaid
flowchart LR
  n0["test_read_write_and_replace"] -->|instantiates| n1["domain.sandbox.paths.files.FileText"]
  n0["test_read_write_and_replace"] -->|calls| n2["domain.sandbox.paths.files.read_file"]
  n0["test_read_write_and_replace"] -->|calls| n3["domain.sandbox.paths.files.write_file"]
  n0["test_read_write_and_replace"] -->|instantiates| n4["domain.sandbox.paths.policy.AccessPolicy"]
  n0["test_read_write_and_replace"] -->|instantiates| n5["domain.sandbox.paths.policy.AccessRoot"]
  n6["test_write_requires_an_existing_writable_parent"] -->|calls| n3["domain.sandbox.paths.files.write_file"]
  n6["test_write_requires_an_existing_writable_parent"] -->|instantiates| n4["domain.sandbox.paths.policy.AccessPolicy"]
  n6["test_write_requires_an_existing_writable_parent"] -->|instantiates| n5["domain.sandbox.paths.policy.AccessRoot"]
```

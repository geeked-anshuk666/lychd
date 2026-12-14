# `tests.unit.system.test_file_preview`

File: `src/backend/tests/unit/system/test_file_preview.py` (31 lines) · group: test

> Verify that Nexus authorizes the opened file before reading from its handle.

## Imports

Internal: `lychd.system.file_preview`, `lychd.system.file_preview.read_preview`

External packages: `os`, `pathlib`, `pytest`, `unittest`

Imported lazily (inside a function or `TYPE_CHECKING`): none

Imported by: nobody

## Symbols

### def `test_verifies_open_descriptor(tmp_path: Path) -> None` · line 13

id: `tests.unit.system.test_file_preview.test_verifies_open_descriptor`

Deny a descriptor naming a different file than the one the path checks approved.

- decorated by: `pytest.mark.unit`
- calls: `os.dup`, `pytest.raises`, `unittest.mock.patch`, `lychd.system.file_preview.read_preview`
- parameters: `tmp_path` (Path)
- local variables: `allowed`, `other`, `root`, `unrelated`

## Call graph (internal only, first 60 edges)

```mermaid
flowchart LR
  n0["test_verifies_open_descriptor"] -->|calls| n1["system.file_preview.read_preview"]
```

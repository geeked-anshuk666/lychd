# `tests.integration.system.test_browse`

File: `src/backend/tests/integration/system/test_browse.py` (100 lines) · group: test

> Verify folder metadata and result limits against the host filesystem.

## Imports

Internal: `lychd.system.browse`, `lychd.system.browse.FolderEntry`, `lychd.system.browse.list_folder`

External packages: `errno`, `pathlib`, `pytest`

Imported lazily (inside a function or `TYPE_CHECKING`): none

Imported by: nobody

## Symbols

### variable `pytestmark` · line 10

id: `tests.integration.system.test_browse.pytestmark`


### def `test_sorted_visible_entries_and_limits(tmp_path: Path) -> None` · line 13

id: `tests.integration.system.test_browse.test_sorted_visible_entries_and_limits`

Return directories first, cap the sorted entries and count only visible items.

- instantiates: `lychd.system.browse.FolderEntry`
- calls: `lychd.system.browse.list_folder`
- parameters: `tmp_path` (Path)
- local variables: `capped`, `entry`, `listing`, `root`, `with_hidden`

### def `test_home_and_relative_paths(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None` · line 40

id: `tests.integration.system.test_browse.test_home_and_relative_paths`

Expand a home directory and reject paths relative to the service working directory.

- calls: `pytest.raises`, `lychd.system.browse.list_folder`
- parameters: `monkeypatch` (pytest.MonkeyPatch), `tmp_path` (Path)
- local variables: `folder`, `relative`

### def `test_native_errors_and_empty_limit(tmp_path: Path) -> None` · line 57

id: `tests.integration.system.test_browse.test_native_errors_and_empty_limit`

Distinguish a missing directory, an ordinary file and a scan with zero results requested.

- calls: `pytest.raises`, `lychd.system.browse.list_folder`
- parameters: `tmp_path` (Path)
- local variables: `empty`, `file`

### def `test_symlink_targets_determine_kind(tmp_path: Path) -> None` · line 77

id: `tests.integration.system.test_browse.test_symlink_targets_determine_kind`

Report links to files and directories under the link name, skipping dangling links.

- calls: `pytest.skip`, `lychd.system.browse.list_folder`
- reads: `errno.ENOTSUP`, `errno.EPERM`
- parameters: `tmp_path` (Path)
- local variables: `directory`, `entry`, `file`, `links`

## Call graph (internal only, first 60 edges)

```mermaid
flowchart LR
  n0["test_sorted_visible_entries_and_limits"] -->|instantiates| n1["system.browse.FolderEntry"]
  n0["test_sorted_visible_entries_and_limits"] -->|calls| n2["system.browse.list_folder"]
  n3["test_home_and_relative_paths"] -->|calls| n2["system.browse.list_folder"]
  n4["test_native_errors_and_empty_limit"] -->|calls| n2["system.browse.list_folder"]
  n5["test_symlink_targets_determine_kind"] -->|calls| n2["system.browse.list_folder"]
```

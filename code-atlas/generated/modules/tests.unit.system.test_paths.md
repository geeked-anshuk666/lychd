# `tests.unit.system.test_paths`

File: `src/backend/tests/unit/system/test_paths.py` (42 lines) · group: test

> Verify current-user roots and the Codex layout on the native platform.

## Imports

Internal: `lychd.system.paths`, `lychd.system.paths.SystemPaths`, `lychd.system.paths.get_config_dir`, `lychd.system.paths.get_config_path`, `lychd.system.paths.get_paths`, `lychd.system.paths.get_runes_dir`

External packages: `pathlib`, `pytest`, `sys`

Imported lazily (inside a function or `TYPE_CHECKING`): none

Imported by: nobody

## Symbols

### def `test_native_layout(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None` · line 12

id: `tests.unit.system.test_paths.test_native_layout`

Resolve the native directories and fixed Codex paths without creating them.

- decorated by: `pytest.mark.unit`
- instantiates: `lychd.system.paths.SystemPaths`
- calls: `lychd.system.paths.get_config_dir`, `lychd.system.paths.get_config_path`, `lychd.system.paths.get_paths`, `lychd.system.paths.get_runes_dir`
- reads: `sys.platform`
- parameters: `monkeypatch` (pytest.MonkeyPatch), `tmp_path` (Path)
- local variables: `expected`, `home`, `layout`, `local`, `override`, `path`, `support`

## Call graph (internal only, first 60 edges)

```mermaid
flowchart LR
  n0["test_native_layout"] -->|instantiates| n1["system.paths.SystemPaths"]
  n0["test_native_layout"] -->|calls| n2["system.paths.get_config_dir"]
  n0["test_native_layout"] -->|calls| n3["system.paths.get_config_path"]
  n0["test_native_layout"] -->|calls| n4["system.paths.get_paths"]
  n0["test_native_layout"] -->|calls| n5["system.paths.get_runes_dir"]
```

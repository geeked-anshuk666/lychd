# `lychd.system.paths`

File: `src/backend/lychd/system/paths.py` (132 lines) · group: source

> Resolve LychD paths for the current host without creating them.

## Imports

Internal: `lychd.config.constants`, `lychd.config.constants.APP_NAME`, `lychd.system.constants`, `lychd.system.constants.PATH_LYCHD_TOML`, `lychd.system.constants.PATH_RUNES_DIR`, `lychd.system.linux`, `lychd.system.linux.constants`, `lychd.system.macos`, `lychd.system.macos.constants`, `lychd.system.windows`, `lychd.system.windows.constants`

External packages: `os`, `pathlib`, `sys`, `typing`

Imported lazily (inside a function or `TYPE_CHECKING`): none

Imported by: `lychd.cli.commands`, `lychd.config.settings`, `tests.unit.cli.test_commands`, `tests.unit.system.test_paths`

## Symbols

### class `SystemPaths(NamedTuple)` · line 15

id: `lychd.system.paths.SystemPaths`

Application-specific directories for one user.

- inherits: `typing.NamedTuple`
- reads: `pathlib.Path`
- annotated as by: `lychd.system.paths.get_paths`
- instantiates by: `lychd.system.paths.get_paths`, `tests.unit.cli.test_commands.test_config_path_prints_only_settings_path`, `tests.unit.system.test_paths.test_native_layout`

### field `config: Path` · line 24

id: `lychd.system.paths.SystemPaths.config`

- reads by: `lychd.system.paths.SystemPaths.config_file`, `lychd.system.paths.SystemPaths.runes_dir`

### field `data: Path` · line 25

id: `lychd.system.paths.SystemPaths.data`


### field `cache: Path` · line 26

id: `lychd.system.paths.SystemPaths.cache`


### method `config_file(self) -> Path` · line 29

id: `lychd.system.paths.SystemPaths.config_file`

Locate the TOML file under the resolved configuration root.

- reads: `lychd.system.constants.PATH_LYCHD_TOML`, `lychd.system.paths.SystemPaths.config`

### method `runes_dir(self) -> Path` · line 38

id: `lychd.system.paths.SystemPaths.runes_dir`

Locate the runes directory under the resolved configuration root.

- reads: `lychd.system.constants.PATH_RUNES_DIR`, `lychd.system.paths.SystemPaths.config`

### def `_base_dir(variable: str, fallback: Path) -> Path` · line 47

id: `lychd.system.paths._base_dir`

Resolve an absolute environment override or a home-relative default.

- calls: `os.environ.get`, `pathlib.Path`, `pathlib.Path.home`
- calls by: `lychd.system.paths.get_paths`
- parameters: `fallback` (Path), `variable` (str)
- local variables: `value`

### def `get_paths() -> SystemPaths` · line 67

id: `lychd.system.paths.get_paths`

Resolve paths for the running platform without creating them.

- instantiates: `lychd.system.paths.SystemPaths`
- calls: `pathlib.Path.home`, `lychd.system.paths._base_dir`
- reads: `sys.platform`, `lychd.config.constants.APP_NAME`, `lychd.system.linux.constants.CACHE_HOME`, `lychd.system.linux.constants.CONFIG_HOME`, `lychd.system.linux.constants.DATA_HOME`, `lychd.system.macos.constants.APPLICATION_SUPPORT`, `lychd.system.macos.constants.CACHES`, `lychd.system.windows.constants.CACHE_DIR`, `lychd.system.windows.constants.LOCAL_APP_DATA`, `lychd.system.windows.constants.ROAMING_APP_DATA`
- annotated as: `lychd.system.paths.SystemPaths`
- calls by: `lychd.system.paths.get_config_dir`, `lychd.system.paths.get_config_path`, `lychd.system.paths.get_runes_dir`, `tests.unit.system.test_paths.test_native_layout`
- local variables: `home`, `local`, `msg`, `roaming`, `support`

### def `get_config_dir() -> Path` · line 96

id: `lychd.system.paths.get_config_dir`

Resolve the daemon configuration directory.

- calls: `lychd.system.paths.get_paths`
- calls by: `tests.unit.system.test_paths.test_native_layout`

### def `get_config_path() -> Path` · line 109

id: `lychd.system.paths.get_config_path`

Resolve the user settings file.

- calls: `lychd.system.paths.get_paths`
- calls by: `lychd.cli.commands.config_path`, `lychd.config.settings.Settings.settings_customise_sources`, `lychd.config.settings.save_settings`, `tests.unit.system.test_paths.test_native_layout`

### def `get_runes_dir() -> Path` · line 122

id: `lychd.system.paths.get_runes_dir`

Resolve the user's default rune directory.

- calls: `lychd.system.paths.get_paths`
- calls by: `tests.unit.system.test_paths.test_native_layout`

## Call graph (internal only, first 60 edges)

```mermaid
flowchart LR
  n0["get_paths"] -->|instantiates| n1["system.paths.SystemPaths"]
  n0["get_paths"] -->|calls| n2["system.paths._base_dir"]
  n3["get_config_dir"] -->|calls| n0["system.paths.get_paths"]
  n4["get_config_path"] -->|calls| n0["system.paths.get_paths"]
  n5["get_runes_dir"] -->|calls| n0["system.paths.get_paths"]
```

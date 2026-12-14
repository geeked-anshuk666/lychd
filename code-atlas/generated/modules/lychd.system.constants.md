# `lychd.system.constants`

File: `src/backend/lychd/system/constants.py` (7 lines) · group: source

> Fixed paths under LychD's application directories on every platform.

## Imports

Internal: none

External packages: `pathlib`, `typing`

Imported lazily (inside a function or `TYPE_CHECKING`): none

Imported by: `lychd.config.settings`, `lychd.system.paths`, `tests.integration.config.conftest`

## Symbols

### variable `PATH_LYCHD_TOML: Final[Path]` · line 6

id: `lychd.system.constants.PATH_LYCHD_TOML`

- reads by: `lychd.config.settings._SettingsValues.check_uniqueness`, `lychd.system.paths.SystemPaths.config_file`, `tests.integration.config.conftest.settings_file`

### variable `PATH_RUNES_DIR: Final[Path]` · line 7

id: `lychd.system.constants.PATH_RUNES_DIR`

- reads by: `lychd.system.paths.SystemPaths.runes_dir`

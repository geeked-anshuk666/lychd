# `tests.integration.config.conftest`

File: `src/backend/tests/integration/config/conftest.py` (28 lines) · group: test

> Isolate the settings file and its environment overrides for configuration tests.

## Imports

Internal: `lychd.config`, `lychd.config.settings`, `lychd.system.constants`, `lychd.system.constants.PATH_LYCHD_TOML`

External packages: `os`, `pathlib`, `pytest`

Imported lazily (inside a function or `TYPE_CHECKING`): none

Imported by: nobody

## Symbols

### def `settings_file(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> Path` · line 13

id: `tests.integration.config.conftest.settings_file`

Redirect settings to a fresh path and clear inherited LychD overrides.

- decorated by: `pytest.fixture`
- reads: `os.environ`, `lychd.config.settings.Settings`, `lychd.system.constants.PATH_LYCHD_TOML`
- parameters: `monkeypatch` (pytest.MonkeyPatch), `tmp_path` (Path)
- local variables: `key`, `path`

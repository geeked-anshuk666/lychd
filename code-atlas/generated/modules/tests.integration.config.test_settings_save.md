# `tests.integration.config.test_settings_save`

File: `src/backend/tests/integration/config/test_settings_save.py` (52 lines) · group: test

> Verify settings publication against both the stored and effective configuration.

## Imports

Internal: `lychd.config`, `lychd.config.settings`

External packages: `pathlib`, `pydantic`, `pytest`

Imported lazily (inside a function or `TYPE_CHECKING`): none

Imported by: nobody

## Symbols

### def `test_save_preserves_toml_source(settings_file: Path, monkeypatch: pytest.MonkeyPatch) -> None` · line 12

id: `tests.integration.config.test_settings_save.test_save_preserves_toml_source`

Preserve comments and CRLF when creating and then replacing the settings file.

- decorated by: `pytest.mark.integration`
- calls: `lychd.config.settings.get_settings`, `lychd.config.settings.save_settings`
- parameters: `monkeypatch` (pytest.MonkeyPatch), `settings_file` (Path)
- local variables: `document`, `port`

### def `test_conflicting_save_keeps_existing_file(settings_file: Path, monkeypatch: pytest.MonkeyPatch, vite_port: int, override_port: str) -> None` · line 33

id: `tests.integration.config.test_settings_save.test_conflicting_save_keeps_existing_file`

Reject either kind of collision and leave the last saved document in place.

- decorated by: `pytest.mark.integration`, `pytest.mark.parametrize`
- calls: `pytest.raises`, `lychd.config.settings.save_settings`
- reads: `pydantic.ValidationError`
- parameters: `monkeypatch` (pytest.MonkeyPatch), `override_port` (str), `settings_file` (Path), `vite_port` (int)
- local variables: `document`, `original`

## Call graph (internal only, first 60 edges)

```mermaid
flowchart LR
  n0["test_save_preserves_toml_source"] -->|calls| n1["config.settings.get_settings"]
  n0["test_save_preserves_toml_source"] -->|calls| n2["config.settings.save_settings"]
  n3["test_conflicting_save_keeps_existing_file"] -->|calls| n2["config.settings.save_settings"]
```

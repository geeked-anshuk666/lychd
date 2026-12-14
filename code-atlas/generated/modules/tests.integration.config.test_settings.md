# `tests.integration.config.test_settings`

File: `src/backend/tests/integration/config/test_settings.py` (41 lines) · group: test

> Verify how application settings combine TOML with environment overrides.

## Imports

Internal: `lychd.config`, `lychd.config.settings`

External packages: `pathlib`, `pydantic`, `pytest`

Imported lazily (inside a function or `TYPE_CHECKING`): none

Imported by: nobody

## Symbols

### def `test_environment_overrides_one_web_setting(settings_file: Path, monkeypatch: pytest.MonkeyPatch) -> None` · line 12

id: `tests.integration.config.test_settings.test_environment_overrides_one_web_setting`

Enable debug through the environment while keeping the TOML app name.

- decorated by: `pytest.mark.integration`
- calls: `lychd.config.settings.get_settings`
- parameters: `monkeypatch` (pytest.MonkeyPatch), `settings_file` (Path)
- local variables: `web`

### def `test_manual_edit_cannot_hide_a_reserved_port(settings_file: Path, monkeypatch: pytest.MonkeyPatch) -> None` · line 30

id: `tests.integration.config.test_settings.test_manual_edit_cannot_hide_a_reserved_port`

Detect conflicting ports in a hand-edited TOML even when an override moves Vite.

- decorated by: `pytest.mark.integration`
- calls: `pytest.raises`, `lychd.config.settings.get_settings`
- reads: `pydantic.ValidationError`
- parameters: `monkeypatch` (pytest.MonkeyPatch), `settings_file` (Path)

## Call graph (internal only, first 60 edges)

```mermaid
flowchart LR
  n0["test_environment_overrides_one_web_setting"] -->|calls| n1["config.settings.get_settings"]
  n2["test_manual_edit_cannot_hide_a_reserved_port"] -->|calls| n1["config.settings.get_settings"]
```

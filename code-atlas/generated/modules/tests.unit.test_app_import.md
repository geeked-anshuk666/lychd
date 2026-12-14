# `tests.unit.test_app_import`

File: `src/backend/tests/unit/test_app_import.py` (19 lines) · group: test

> Check the app factory's import boundary.

## Imports

Internal: `lychd`, `lychd.app`

External packages: `pathlib`, `pytest`, `subprocess`, `sys`

Imported lazily (inside a function or `TYPE_CHECKING`): none

Imported by: nobody

## Symbols

### def `test_factory_import_without_server_dependencies() -> None` · line 13

id: `tests.unit.test_app_import.test_factory_import_without_server_dependencies`

Import the ASGI entry point with site packages and environment overrides disabled.

- decorated by: `pytest.mark.unit`
- calls: `pathlib.Path`, `subprocess.run`
- reads: `sys.executable`

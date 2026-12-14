# `tests.unit.cli.test_commands`

File: `src/backend/tests/unit/cli/test_commands.py` (44 lines) · group: test

> Verify the standalone help and config-path commands.

## Imports

Internal: `lychd.cli`, `lychd.cli.commands`, `lychd.system`, `lychd.system.paths`

External packages: `click`, `pathlib`, `pytest`

Imported lazily (inside a function or `TYPE_CHECKING`): none

Imported by: nobody

## Symbols

### def `test_cli_shows_root_help(args: list[str]) -> None` · line 14

id: `tests.unit.cli.test_commands.test_cli_shows_root_help`

Match `--help` and list config-path from either help entry point.

- decorated by: `pytest.mark.parametrize`, `pytest.mark.unit`
- calls: `click.testing.CliRunner`
- reads: `lychd.cli.commands.cli`
- parameters: `args` (list[str])
- local variables: `help_option`, `result`, `runner`

### def `test_config_path_prints_only_settings_path(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None` · line 30

id: `tests.unit.cli.test_commands.test_config_path_prints_only_settings_path`

Print one line with the settings filename joined to the config directory.

- decorated by: `pytest.mark.unit`
- instantiates: `lychd.system.paths.SystemPaths`
- calls: `click.testing.CliRunner`
- reads: `lychd.cli.commands.cli`
- parameters: `monkeypatch` (pytest.MonkeyPatch), `tmp_path` (Path)
- local variables: `config`, `result`

## Call graph (internal only, first 60 edges)

```mermaid
flowchart LR
  n0["test_config_path_prints_only_settings_path"] -->|instantiates| n1["system.paths.SystemPaths"]
```

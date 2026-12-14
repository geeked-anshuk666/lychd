# `lychd.cli.commands`

File: `src/backend/lychd/cli/commands.py` (36 lines) · group: source

> Define the help and config-path commands shared by LychD and Litestar.

## Imports

Internal: `lychd.__about__`, `lychd.__about__.__version__`, `lychd.config.constants`, `lychd.config.constants.APP_NAME`, `lychd.system.paths`, `lychd.system.paths.get_config_path`

External packages: `click`

Imported lazily (inside a function or `TYPE_CHECKING`): `lychd.system.paths`, `lychd.system.paths.get_config_path`

Imported by: `lychd.__main__`, `lychd.server.core`, `tests.integration.cli.test_diagnostics`, `tests.unit.cli.test_commands`

## Symbols

### def `show_help() -> None` · line 10

id: `lychd.cli.commands.show_help`

Print the root command's help to stdout.

- decorated by: `click.command`
- calls: `click.echo`, `click.get_current_context`
- reads by: `lychd.cli.commands`

### def `config_path() -> None` · line 16

id: `lychd.cli.commands.config_path`

Print the path to lychd.toml for the current host and user.

- decorated by: `click.command`
- calls: `click.echo`, `lychd.system.paths.get_config_path`
- reads by: `lychd.cli.commands`

### variable `COMMANDS: tuple[click.Command, ...]` · line 23

id: `lychd.cli.commands.COMMANDS`

- reads by: `lychd.server.core.AppInit.on_cli_init`

### def `cli(ctx: click.Context) -> None` · line 29

id: `lychd.cli.commands.cli`

Show help when LychD runs without a command.

- decorated by: `click.group`, `click.pass_context`, `click.version_option`
- calls: `click.echo`
- calls by: `lychd.__main__.main`
- reads by: `tests.unit.cli.test_commands.test_cli_shows_root_help`, `tests.unit.cli.test_commands.test_config_path_prints_only_settings_path`
- parameters: `ctx` (click.Context)

## Call graph (internal only, first 60 edges)

```mermaid
flowchart LR
  n0["config_path"] -->|calls| n1["system.paths.get_config_path"]
```

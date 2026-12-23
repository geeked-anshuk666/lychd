"""Define the help and config-path commands shared by LychD and Litestar."""

import click

from lychd.__about__ import __version__
from lychd.config.constants import APP_NAME


@click.command("help")
def show_help() -> None:
    """Print the root command's help to stdout."""
    click.echo(click.get_current_context().find_root().get_help())


@click.command()
def config_path() -> None:
    """Print the path to lychd.toml for the current host and user."""
    from lychd.system.paths import get_config_path

    click.echo(get_config_path())


COMMANDS: tuple[click.Command, ...] = (config_path, show_help)


@click.group(commands=COMMANDS, invoke_without_command=True, help=f"{APP_NAME} command-line interface.")
@click.version_option(version=__version__, prog_name=APP_NAME)
@click.pass_context
def cli(ctx: click.Context) -> None:
    """Show help when LychD runs without a command.

    Args:
        ctx (click.Context): Context for the root group, including the selected subcommand, if any.
    """
    if ctx.invoked_subcommand is None:
        click.echo(ctx.get_help())


def _register_database_commands() -> None:
    """Add the `db` group. Its heavy imports happen only when a `db` command runs."""
    from lychd.cli.db import db_group

    cli.add_command(db_group)


_register_database_commands()

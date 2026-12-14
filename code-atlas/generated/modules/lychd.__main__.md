# `lychd.__main__`

File: `src/backend/lychd/__main__.py` (14 lines) · group: source

> Command-line entry point for LychD.

## Imports

Internal: `lychd.cli.commands`, `lychd.cli.commands.cli`, `lychd.config.logging`, `lychd.config.logging.configure_cli_logging`

External packages: none

Imported lazily (inside a function or `TYPE_CHECKING`): `lychd.cli.commands`, `lychd.cli.commands.cli`, `lychd.config.logging`, `lychd.config.logging.configure_cli_logging`

Imported by: nobody

## Symbols

### def `main() -> None` · line 4

id: `lychd.__main__.main`

Run the CLI with the process arguments.

- calls: `lychd.cli.commands.cli`, `lychd.config.logging.configure_cli_logging`
- calls by: `lychd.__main__`

## Call graph (internal only, first 60 edges)

```mermaid
flowchart LR
  n0["main"] -->|calls| n1["cli.commands.cli"]
  n0["main"] -->|calls| n2["config.logging.configure_cli_logging"]
```

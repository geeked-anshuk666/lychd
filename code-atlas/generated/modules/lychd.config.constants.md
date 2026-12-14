# `lychd.config.constants`

File: `src/backend/lychd/config/constants.py` (7 lines) · group: source

> Shared application name and default server listener.

## Imports

Internal: none

External packages: `typing`

Imported lazily (inside a function or `TYPE_CHECKING`): none

Imported by: `lychd.cli.commands`, `lychd.config.db`, `lychd.config.server`, `lychd.config.settings`, `lychd.system.paths`

## Symbols

### variable `APP_NAME: Final` · line 5

id: `lychd.config.constants.APP_NAME`

- reads by: `lychd.config.db.build_database_config`, `lychd.config.server.WebSettings`, `lychd.system.paths.get_paths`

### variable `DEFAULT_SERVER_HOST: Final` · line 6

id: `lychd.config.constants.DEFAULT_SERVER_HOST`

- reads by: `lychd.config.server.ServerSettings`, `lychd.config.settings.ViteSettings`

### variable `DEFAULT_SERVER_PORT: Final` · line 7

id: `lychd.config.constants.DEFAULT_SERVER_PORT`

- reads by: `lychd.config.server.ServerSettings`

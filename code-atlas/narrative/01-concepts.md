# 01. Concepts you need before reading the code

Reviewed at the commit in `REVIEWED_AT`. Source of truth is always the code; this file explains it.

## `lychd.toml`

`lychd.toml` is the **user's settings file**: one TOML file per user, in LychD's configuration directory ("the Codex" in project vocabulary).

**Where it is.** `system/paths.py: get_config_path()` returns `<config dir>/lychd.toml`. `get_paths()` picks the config dir by OS:

| OS | Config dir |
| --- | --- |
| Linux | `$XDG_CONFIG_HOME/lychd`, else `~/.config/lychd` (an absolute `XDG_CONFIG_HOME` only) |
| macOS | `~/Library/Application Support/lychd` |
| Windows | `%APPDATA%\lychd` |

Run `uv run --locked lychd config-path` to print the exact path. The file may not exist yet. A missing file is fine: every setting has a default.

**What is in it.** Four top-level tables, defined in `config/settings.py` (`_SettingsValues`):

| Table | Model | Controls |
| --- | --- | --- |
| `[server]` | `config/server.py: ServerSettings` | `host`, `port`, `reload`, `workers`, `keep_alive`, and nested `[server.database]`, `[server.web]`, `[server.logging]`, `[server.jobs]` |
| `[lychd]` | `settings.py: LychdSettings` | `models_dir`, Soulstone mounts, `library_sources` (read-only dirs), `work_sources` (read-write dirs), `alliances` |
| `[execution]` | `config/execution.py: ExecutionSettings` | `mode` (native/vessel/tomb), `sandbox`, `timeout_seconds`, `max_output_bytes`, `allowed_commands` |
| `[vite]` | `settings.py: ViteSettings` | frontend dev server settings |

**How it is loaded** (`config/settings.py`). `Settings` is a `pydantic-settings` class. Highest priority first: constructor arguments, **environment variables**, `.env`, **`lychd.toml`**, secrets files, then the model defaults. Environment variables use `__` for nesting: `SERVER__DATABASE__URL=postgresql://...` overrides `[server.database] url`. `get_settings()` returns a fresh `Settings()` each call, and `create_app()` calls it once at startup.

**Validation.** Models use Pydantic, so wrong types or unknown keys (`extra="forbid"` on `LychdSettings`, `ViteSettings`, `ExecutionSettings`) fail at startup. Before applying env overrides, the TOML file alone is validated, so a clash in the file cannot be hidden by an override. `config/unique.py` adds a "reservation" check: fields marked `HOST_PORT` (server port, vite port, soulstone ports) must not collide.

**Writing it.** `save_settings(toml_text)` validates a candidate and then `config/toml.py: staged_toml` writes a temp file beside the target and atomically replaces it only if validation passed. A TODO(#26) says later only the host "Updater" should be allowed to replace the active file.

**Secrets are not meant to live here.** Fields such as `secret_key`, `nexus_read_token`, `nexus_operator_token` and `database.password` are `exclude=True`, `repr=False`: they come from environment or secret stores and are not written back out.

## Runes

A **rune** is a small TOML file that configures **one component**. `lychd.toml` is the global settings file; runes are per-component files. From the project docs (`docs/lexicon/inner-tongue.md`): "A TOML configuration file describing a component, such as a Portal or a Soulstone." The planned location is `<config dir>/runes/animator/soulstones/*.toml` and `.../portals/*.toml` (`docs/covenants/13-layout.md`); `system/constants.py: PATH_RUNES_DIR` and `system/paths.py: get_runes_dir()` give the directory.

**In code today** (`config/runes/`, 64 lines in total):

- `base.py: RuneConfig` is the abstract base: a Pydantic model with `extra="forbid"`, so a typo in a rune file is an error.
- `animation.py` defines the shapes:
  - `AnimatorConfig(RuneConfig)`: `name`, `description`, `base_url`.
  - `SoulstoneConfig(AnimatorConfig)`: a **locally** run model: `runtime`, `model_path`, `port` (marked `HOST_PORT` so two soulstones cannot share a port).
  - `PortalConfig(AnimatorConfig)`: a **remote** provider: `provider_name`, `api_key_secret_name` (the *name* of a stored secret, not the key).
- `protocol.py: Runic[T]` is a Protocol for runtime objects that expose `.rune`.
- `domain/animation/animators.py: Animator[C, R]` is the runtime handle pairing a connector with its rune.

**What does not exist yet.** There is no code that *reads* rune files from disk, writes them (a `TODO(#18)` in `config/toml.py` says to render them with descriptions), or turns them into service files. That is issue #18 (`lychd bind`). Today runes are only Pydantic classes.

**Rune vs `lychd.toml` in one line:** `lychd.toml` = settings of the whole installation; a rune = definition of one model runtime (and later other components).

## "Plugins" in `server/plugins.py`: not dependency injection

They are **Litestar plugins**, a different feature from Litestar's dependency injection (DI).

| | Litestar plugin | Litestar dependency injection |
| --- | --- | --- |
| When it acts | While the application is being **built** (and for the CLI, serialization, OpenAPI) | While a request is being **handled** |
| What it does | Receives the app configuration and changes it: registers routes, middleware, dependencies, lifespan hooks, CLI commands, type handlers | Supplies values to route handler parameters: `dependencies={"db": Provide(get_db)}` and the handler takes `db` as an argument |
| In this repo | `GranianPlugin`, `StructlogPlugin`, `ProblemDetailsPlugin`, `SQLAlchemyPlugin`, `QueuePlugin`, and our own `AppInit` | Not used directly in the code I read |

Mechanics: `Litestar(plugins=[...])` calls each plugin's hook methods. `AppInit` (`server/core.py`) implements `on_app_init(app_config)`, which edits `AppConfig` in place (OpenAPI, CORS, CSRF, route handlers, and the extra plugins from `build_plugins`), and `on_cli_init(cli)`, which adds commands to the Litestar CLI. Litestar finds those methods by protocol, with no base class needed.

**They connect to DI indirectly.** (This part comes from Advanced Alchemy's documented behavior and I did not open the installed package to confirm it.) `SQLAlchemyPlugin` registers, as part of its setup, dependency providers for the database engine and session (and a request-scoped transaction handler through `before_send_handler="autocommit"` in `config/db.py`). Routes could then ask for a session by parameter name. So a plugin is one way to *install* DI providers, but "plugin" itself means "app extension".

**Why only some are added** (`server/plugins.py: build_plugins`): `SQLAlchemyPlugin` and `QueuePlugin` are appended only when `build_database_config` returns a configuration. That is how Vessel starts without a database (the "memory profile").

## Other vocabulary

| Term | Meaning in this repo |
| --- | --- |
| Vessel | The backend app: Litestar HTTP server built by `lychd.app:create_app`. |
| Reactor | Planned host service that starts Vessel and switches model runtimes. Not in code. |
| Codex | The configuration directory: `lychd.toml` plus `runes/`. |
| Crypt | The local data directory. |
| Altar / Nexus | The web UI / its settings section. |
| Soulstone / Portal | A local model runtime / a remote provider. Both are Animators. |
| Coffin | An OS sandbox profile wrapped around a process. |
| Memory profile | Running with no PostgreSQL. |
| Queue / worker | `litestar-queues` stores jobs in PostgreSQL. A separate `queues run` process executes them. |

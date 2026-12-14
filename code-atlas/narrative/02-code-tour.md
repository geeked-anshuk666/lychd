# 02. A tour of the code

Reviewed at the commit in `REVIEWED_AT`. For per-symbol detail open the matching page in `../generated/modules/`. For the picture, open `../generated/graph.html`.

## Packages under `src/backend/lychd/`

| Package | Role | Depends on (from the atlas) |
| --- | --- | --- |
| `app.py` | `create_app()`: the ASGI entry point. | `config.settings`, `server.core` |
| `__main__.py`, `cli/` | The `lychd` command (click): `help`, `config-path`, and the `worker-probe` command that Litestar's CLI also gets. | `config`, `server`, `system` |
| `config/` | Pydantic settings models, loading, validation, builders for the database / queue / logging / CORS-CSRF components, rune schemas. | `system` (paths), `lib` |
| `server/` | `AppInit` plugin, plugin list builder, background job definitions. | `config`, `domain`, `cli` (lazy) |
| `domain/` | Behaviour: Nexus routes (file preview, sandbox Paths and Execution), sandbox policy, animation handles. | `config`, `system` |
| `system/` | OS facts: path resolution, process launching, file access. `linux/`, `macos/`, `windows/` hold constants only; `services/` and `templates/` are empty. | `config` (constants) |
| `db/migrations/` | Alembic environment and the one migration. | n/a |
| `lib/` | Small helpers: Problem Details error mapping, logging helpers. | n/a |

The atlas's package diagram (`../generated/overview.md`) is the authoritative dependency picture. Note `server -> cli` and `cli -> server`: both are lazy imports inside functions, so there is no import-time cycle.

## What happens when you start Vessel

`litestar --app lychd.app:create_app run`:

1. Litestar imports `lychd.app` (cheap: only `AppInit` and `health` at module level) and calls `create_app()`.
2. `create_app` → `config.settings.get_settings()` builds `Settings` from defaults, `lychd.toml` and environment.
3. `Litestar(plugins=[AppInit(settings.server, paths=settings.lychd, execution=settings.execution)])`.
4. Litestar calls `AppInit.on_app_init(app_config)`: sets debug and OpenAPI, calls `server.plugins.build_plugins` (adds Granian, Structlog, ProblemDetails, and SQLAlchemy + Queue only if PostgreSQL is configured), builds CORS and CSRF configs, and registers routes: `GET /health`, the Nexus file preview, Paths routes, and the Execution route.
5. For CLI use, Litestar also calls `AppInit.on_cli_init(cli)`, which adds the shared commands and `worker-probe`.

The worker is a separate process: `litestar ... queues run` builds the same app, so the same plugins, but only runs the queue consumer. It executes the task `lychd.worker.probe` from `server/jobs.py`.

## Where to look for what

| You want to know | Open |
| --- | --- |
| What a setting is and its default | `generated/modules/lychd.config.server.md`, `lychd.config.db.md`, `lychd.config.settings.md` |
| How the database connection is built | `lychd.config.db.build_database_config` |
| Which routes exist | `lychd.server.core.AppInit.on_app_init` |
| How file/command permissions are decided | `generated/modules/lychd.domain.sandbox.*` and `lychd.domain.altar.nexus.sandbox.*` |
| How worker jobs work | `lychd.server.jobs`, `lychd.cli.worker`, `lychd.config.jobs`, and `e2e/test_worker.py` |
| How paths are chosen per OS | `lychd.system.paths` |
| What tests cover | modules under `tests.*` (group "test"): their "calls" lists show what they exercise |

## Reading a generated page

Each symbol lists: **calls / instantiates** (outgoing), **reads / writes** (variables and fields it touches), **decorated by**, **annotated as** (types used in hints), and the reverse lists ("called by", "read by", ...). Parameters and local variables are listed under each function. `ext:` names are third-party code.

## More detail

`../../Github-issues-new-lychd-11th-December-2026/issue-19-detailed-12thdecember.md` explains the startup path with a view to issue #19.

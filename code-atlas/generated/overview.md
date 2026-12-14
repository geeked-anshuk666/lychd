# Code atlas overview

Generated from commit `afafafd` on `code-atlas`

## Counts

Nodes: class 47, external 308, field 139, function 147, local 381, method 22, module 97, param 212, var 41

Edges: annotated_as 53, calls 691, contains 989, decorated_by 120, imports 1047, inherits 27, instantiates 98, reads 419, writes 17

## Package dependencies (imports between sub-packages)

```mermaid
flowchart LR
  lychd___main__["lychd.__main__"] -->|1| lychd_cli["lychd.cli"]
  lychd___main__["lychd.__main__"] -->|1| lychd_config["lychd.config"]
  lychd_app["lychd.app"] -->|1| lychd_config["lychd.config"]
  lychd_app["lychd.app"] -->|1| lychd_server["lychd.server"]
  lychd_cli["lychd.cli"] -->|1| lychd___about__["lychd.__about__"]
  lychd_cli["lychd.cli"] -->|1| lychd_config["lychd.config"]
  lychd_cli["lychd.cli"] -->|1| lychd_server["lychd.server"]
  lychd_cli["lychd.cli"] -->|1| lychd_system["lychd.system"]
  lychd_config["lychd.config"] -->|1| lychd_lib["lychd.lib"]
  lychd_config["lychd.config"] -->|2| lychd_system["lychd.system"]
  lychd_domain["lychd.domain"] -->|11| lychd_config["lychd.config"]
  lychd_domain["lychd.domain"] -->|5| lychd_system["lychd.system"]
  lychd_server["lychd.server"] -->|1| lychd___about__["lychd.__about__"]
  lychd_server["lychd.server"] -->|2| lychd_cli["lychd.cli"]
  lychd_server["lychd.server"] -->|8| lychd_config["lychd.config"]
  lychd_server["lychd.server"] -->|4| lychd_domain["lychd.domain"]
  lychd_server["lychd.server"] -->|1| lychd_lib["lychd.lib"]
  lychd_system["lychd.system"] -->|1| lychd_config["lychd.config"]
  tests["tests"] -->|2| lychd["lychd"]
  tests["tests"] -->|3| lychd_app["lychd.app"]
  tests["tests"] -->|4| lychd_cli["lychd.cli"]
  tests["tests"] -->|22| lychd_config["lychd.config"]
  tests["tests"] -->|12| lychd_domain["lychd.domain"]
  tests["tests"] -->|1| lychd_server["lychd.server"]
  tests["tests"] -->|9| lychd_system["lychd.system"]
```

## Most connected symbols (excluding `contains`)

| symbol | kind | links |
| --- | --- | --- |
| `pathlib` | external | 39 |
| `typing` | external | 35 |
| `lychd.config.settings` | module | 31 |
| `lychd.server.core` | module | 31 |
| `lychd.config.db.build_database_config` | function | 31 |
| `lychd.config.server.ServerSettings` | class | 31 |
| `lychd.config.settings.LychdSettings` | class | 29 |
| `pathlib.Path` | external | 28 |
| `lychd.domain.sandbox.paths.policy.AccessPolicy` | class | 28 |
| `pytest.mark.integration` | external | 25 |
| `pytest.mark.unit` | external | 25 |
| `lychd.system.processes.run_process` | function | 24 |
| `pytest` | external | 22 |
| `lychd.config.server` | module | 22 |
| `lychd.config.logging._build_logging_config` | function | 22 |
| `litestar` | external | 21 |
| `lychd.system.file_access.replace_regular_file` | function | 21 |
| `lychd.config.execution.ExecutionSettings` | class | 20 |
| `lychd.domain.altar.nexus.security` | module | 20 |
| `lychd.system.paths` | module | 19 |
| `lychd.domain.altar.nexus.sandbox.execution.controllers` | module | 19 |
| `lychd.system.paths.get_paths` | function | 19 |
| `pytest.raises` | external | 19 |
| `lychd.system.processes` | module | 18 |
| `lychd.domain.sandbox.paths.guard.check_access` | function | 18 |

## External packages used (number of importing modules)

`pathlib` (39), `typing` (35), `pytest` (22), `litestar` (21), `pydantic` (17), `sys` (13), `collections` (11), `os` (11), `dataclasses` (8), `advanced_alchemy` (7), `json` (5), `subprocess` (5), `litestar_queues` (5), `unittest` (5), `click` (4), `abc` (4), `http` (4), `uuid` (3), `sqlalchemy` (3), `secrets` (2), `time` (2), `asyncio` (2), `structlog` (2), `contextlib` (2), `alembic` (2), `stat` (2), `httpx2` (2), `testcontainers` (1), `logging` (1), `pydantic_settings` (1), `tempfile` (1), `functools` (1), `inspect` (1), `hmac` (1), `pydantic_ai` (1), `unicodedata` (1), `litestar_granian` (1), `heapq` (1), `fcntl` (1), `math` (1), `selectors` (1), `shutil` (1), `signal` (1), `ctypes` (1), `msvcrt` (1), `errno` (1), `re` (1)

## Modules

| module | lines | doc |
| --- | --- | --- |
| [e2e.test_worker](modules/e2e.test_worker.md) | 90 | Verify the installed worker CLI against a fresh PostgreSQL container. |
| [lychd](modules/lychd.md) | 5 | LychD application, domain contracts, and host integrations. |
| [lychd.__about__](modules/lychd.__about__.md) | 3 | Package version used by release tooling, the CLI, and OpenAPI. |
| [lychd.__main__](modules/lychd.__main__.md) | 14 | Command-line entry point for LychD. |
| [lychd.app](modules/lychd.app.md) | 32 | Create the ASGI application for the lychd.app:create_app entry point. |
| [lychd.cli](modules/lychd.cli.md) | 5 | Operator commands for LychD. |
| [lychd.cli.commands](modules/lychd.cli.commands.md) | 36 | Define the help and config-path commands shared by LychD and Litestar. |
| [lychd.cli.worker](modules/lychd.cli.worker.md) | 61 | Submit a worker probe or retrieve its persisted result by task ID. |
| [lychd.config](modules/lychd.config.md) | 9 | Read user configuration with settings.get_settings and save a TOML document with settings.save_settings. |
| [lychd.config.commands](modules/lychd.config.commands.md) | 10 | List the trusted native programs that Settings and Vessel can select. |
| [lychd.config.components](modules/lychd.config.components.md) | 50 | Build Litestar CORS and CSRF middleware from web settings. |
| [lychd.config.constants](modules/lychd.config.constants.md) | 7 | Shared application name and default server listener. |
| [lychd.config.db](modules/lychd.config.db.md) | 185 | Validate PostgreSQL settings and build the optional async SQLAlchemy configuration. |
| [lychd.config.execution](modules/lychd.config.execution.md) | 41 | Define ExecutionSettings for approved workload placement, confinement, and limits. |
| [lychd.config.jobs](modules/lychd.config.jobs.md) | 38 | Configure the external worker and its PostgreSQL queue from [server.jobs]. |
| [lychd.config.logging](modules/lychd.config.logging.md) | 154 | Configure CLI diagnostics and the Litestar HTTP and application loggers. |
| [lychd.config.runes](modules/lychd.config.runes.md) | 1 | Typed TOML configuration for extensions. |
| [lychd.config.runes.animation](modules/lychd.config.runes.animation.md) | 33 | TOML rune settings for local Soulstones and remote Portals. |
| [lychd.config.runes.base](modules/lychd.config.runes.base.md) | 11 | Define the shared validation policy for TOML rune schemas. |
| [lychd.config.runes.protocol](modules/lychd.config.runes.protocol.md) | 19 | The runtime contract for configured runes. |
| [lychd.config.server](modules/lychd.config.server.md) | 86 | Define the settings for the [server] table and its web, logging, and jobs sections. |
| [lychd.config.settings](modules/lychd.config.settings.md) | 189 | Load LychD settings and validate changes before replacing the user's TOML file. |
| [lychd.config.toml](modules/lychd.config.toml.md) | 33 | Use staged_toml to validate a proposed TOML file before publishing it atomically. |
| [lychd.config.unique](modules/lychd.config.unique.md) | 118 | Check field values reserved by settings and rune declarations in one installation. |
| [lychd.db](modules/lychd.db.md) | 1 | Asynchronous PostgreSQL integration. |
| [lychd.db.migrations](modules/lychd.db.migrations.md) | 1 | Alembic's migration environment and revision template for PostgreSQL. |
| [lychd.db.migrations.env](modules/lychd.db.migrations.env.md) | 48 | Run Alembic migrations with the engine and metadata supplied by Advanced Alchemy. |
| [lychd.db.migrations.versions.0001_queue_tables](modules/lychd.db.migrations.versions.0001_queue_tables.md) | 137 | Create the PostgreSQL tables used by litestar-queues 0.16.2. |
| [lychd.domain](modules/lychd.domain.md) | 1 | LychD domain models and contracts. |
| [lychd.domain.altar](modules/lychd.domain.altar.md) | 1 | Serve Altar's HTTP features. Nexus handles operator inspection and configuration. |
| [lychd.domain.altar.nexus](modules/lychd.domain.altar.nexus.md) | 1 | Serve operator file previews and inspect service permissions and execution settings. |
| [lychd.domain.altar.nexus.files](modules/lychd.domain.altar.nexus.files.md) | 113 | Build the token-protected Nexus file preview route from this instance's operator grants. |
| [lychd.domain.altar.nexus.sandbox](modules/lychd.domain.altar.nexus.sandbox.md) | 1 | Inspect configured Paths and Execution in Nexus. |
| [lychd.domain.altar.nexus.sandbox.execution](modules/lychd.domain.altar.nexus.sandbox.execution.md) | 1 | Inspect approved execution settings and report launcher availability. |
| [lychd.domain.altar.nexus.sandbox.execution.controllers](modules/lychd.domain.altar.nexus.sandbox.execution.controllers.md) | 65 | Register the Nexus Execution view without launching any commands. |
| [lychd.domain.altar.nexus.sandbox.execution.schemas](modules/lychd.domain.altar.nexus.sandbox.execution.schemas.md) | 28 | Describe Nexus Execution settings and locally detected command availability. |
| [lychd.domain.altar.nexus.sandbox.paths](modules/lychd.domain.altar.nexus.sandbox.paths.md) | 1 | Inspect configured grants and select visible directories for Nexus Paths. |
| [lychd.domain.altar.nexus.sandbox.paths.controllers](modules/lychd.domain.altar.nexus.sandbox.paths.controllers.md) | 89 | Register the Nexus Paths settings and directory picker routes. |
| [lychd.domain.altar.nexus.sandbox.paths.schemas](modules/lychd.domain.altar.nexus.sandbox.paths.schemas.md) | 11 | Describe configured source roots in the Nexus Paths response. |
| [lychd.domain.altar.nexus.security](modules/lychd.domain.altar.nexus.security.md) | 58 | Build guards for the separately configured Nexus bearer credentials. |
| [lychd.domain.animation](modules/lychd.domain.animation.md) | 1 | Model runtimes and their capability connectors. |
| [lychd.domain.animation.animators](modules/lychd.domain.animation.animators.md) | 55 | Typed handles for local and remote animator runtimes. |
| [lychd.domain.animation.capabilities](modules/lychd.domain.animation.capabilities.md) | 7 | Reserve the base type for future animation capability contracts. |
| [lychd.domain.animation.connectors](modules/lychd.domain.animation.connectors.md) | 70 | Endpoint and capability interfaces implemented by animator connectors. |
| [lychd.domain.animation.schemas](modules/lychd.domain.animation.schemas.md) | 1 | Animation domain schemas. |
| [lychd.domain.animation.schemas.model_info](modules/lychd.domain.animation.schemas.model_info.md) | 13 | Model information advertised by a connector. |
| [lychd.domain.sandbox](modules/lychd.domain.sandbox.md) | 5 | Enforce approved path and command restrictions within Vessel. |
| [lychd.domain.sandbox.execution](modules/lychd.domain.sandbox.execution.md) | 1 | Check approved command arguments and run trusted catalog commands with configured limits. |
| [lychd.domain.sandbox.execution.arguments](modules/lychd.domain.sandbox.execution.arguments.md) | 33 | Use check_command to accept only approved, fixed-purpose commands and arguments. |
| [lychd.domain.sandbox.paths](modules/lychd.domain.sandbox.paths.md) | 6 | Apply the approved profile to paths handled by Vessel. |
| [lychd.domain.sandbox.paths.files](modules/lychd.domain.sandbox.paths.files.md) | 65 | Read and replace text files permitted by a workload's approved path policy. |
| [lychd.domain.sandbox.paths.grants](modules/lychd.domain.sandbox.paths.grants.md) | 106 | Prepare candidate source lists with `share_path` and `unshare_path`. |
| [lychd.domain.sandbox.paths.guard](modules/lychd.domain.sandbox.paths.guard.md) | 122 | Resolve a requested path and enforce the approved profile's sharing rules. |
| [lychd.domain.sandbox.paths.policy](modules/lychd.domain.sandbox.paths.policy.md) | 73 | Define the approved paths and freeze their locations for one profile revision. |
| [lychd.domain.sandbox.service](modules/lychd.domain.sandbox.service.md) | 51 | Run an approved native command through Vessel Restrictions and the system launcher. |
| [lychd.lib](modules/lychd.lib.md) | 1 | Shared server behavior for HTTP error responses (exceptions) and exception logging (log). |
| [lychd.lib.exceptions](modules/lychd.lib.exceptions.md) | 74 | Configure Problem Details responses and classify errors for HTTP exception logging. |
| [lychd.lib.log](modules/lychd.lib.log.md) | 30 | Use log_server_error to record exceptions from Litestar connections. |
| [lychd.server](modules/lychd.server.md) | 1 | Litestar server assembly. The core module registers HTTP and CLI hooks, and plugins builds the ordered plugin list. |
| [lychd.server.core](modules/lychd.server.core.md) | 119 | Use AppInit to register HTTP components and CLI commands with Litestar. |
| [lychd.server.jobs](modules/lychd.server.jobs.md) | 29 | Operator diagnostics run by the external PostgreSQL worker. |
| [lychd.server.plugins](modules/lychd.server.plugins.md) | 51 | Build the ordered Litestar plugins for one application instance. |
| [lychd.system](modules/lychd.system.md) | 8 | Host operating system conventions and filesystem operations. |
| [lychd.system.browse](modules/lychd.system.browse.md) | 93 | List files and directories visible to the current process with `list_folder`. |
| [lychd.system.constants](modules/lychd.system.constants.md) | 7 | Fixed paths under LychD's application directories on every platform. |
| [lychd.system.file_access](modules/lychd.system.file_access.md) | 147 | Read and replace approved regular files using host directory descriptors. |
| [lychd.system.file_preview](modules/lychd.system.file_preview.md) | 85 | Read a bounded UTF-8 preview through a file descriptor verified against the approved roots. |
| [lychd.system.linux](modules/lychd.system.linux.md) | 1 | Linux host conventions. |
| [lychd.system.linux.constants](modules/lychd.system.linux.constants.md) | 7 | Default XDG base directories relative to the user's home. |
| [lychd.system.macos](modules/lychd.system.macos.md) | 1 | macOS host conventions. |
| [lychd.system.macos.constants](modules/lychd.system.macos.constants.md) | 6 | macOS user Library locations relative to the user's home. |
| [lychd.system.paths](modules/lychd.system.paths.md) | 132 | Resolve LychD paths for the current host without creating them. |
| [lychd.system.processes](modules/lychd.system.processes.md) | 262 | Run finite native catalog jobs with bounded output and Linux process-group cleanup. |
| [lychd.system.windows](modules/lychd.system.windows.md) | 1 | Windows host conventions. |
| [lychd.system.windows.constants](modules/lychd.system.windows.constants.md) | 7 | Default Windows AppData locations and the cache directory under local app data. |
| [lychd.system.windows.file_handle](modules/lychd.system.windows.file_handle.md) | 35 | Resolve the final Windows path from the same open handle used to read a Nexus preview. |
| [tests.integration.cli.test_diagnostics](modules/tests.integration.cli.test_diagnostics.md) | 55 | Verify CLI logging on a terminal and through a pipe. |
| [tests.integration.cli.test_worker_probe](modules/tests.integration.cli.test_worker_probe.md) | 36 | Check the operator's worker-probe command when PostgreSQL is disabled. |
| [tests.integration.config.conftest](modules/tests.integration.config.conftest.md) | 28 | Isolate the settings file and its environment overrides for configuration tests. |
| [tests.integration.config.test_migrations](modules/tests.integration.config.test_migrations.md) | 36 | Exercise the bundled Alembic environment. |
| [tests.integration.config.test_settings](modules/tests.integration.config.test_settings.md) | 41 | Verify how application settings combine TOML with environment overrides. |
| [tests.integration.config.test_settings_save](modules/tests.integration.config.test_settings_save.md) | 52 | Verify settings publication against both the stored and effective configuration. |
| [tests.integration.domain.sandbox.paths.test_sandbox_files](modules/tests.integration.domain.sandbox.paths.test_sandbox_files.md) | 53 | Exercise approved text I/O through the host descriptor adapter. |
| [tests.integration.nexus.test_files](modules/tests.integration.nexus.test_files.md) | 162 | Verify the Nexus read grant, OS file boundary, and error responses through Vessel's HTTP API. |
| [tests.integration.nexus.test_nexus_sandbox](modules/tests.integration.nexus.test_nexus_sandbox.md) | 73 | Exercise the Nexus Sandbox HTTP contracts through Vessel's normal routes. |
| [tests.integration.system.test_browse](modules/tests.integration.system.test_browse.md) | 100 | Verify folder metadata and result limits against the host filesystem. |
| [tests.integration.test_app](modules/tests.integration.test_app.md) | 319 | Verify ASGI startup, plugin registration, and HTTP liveness. |
| [tests.unit.cli.test_commands](modules/tests.unit.cli.test_commands.md) | 44 | Verify the standalone help and config-path commands. |
| [tests.unit.config.test_db](modules/tests.unit.config.test_db.md) | 14 | Verify the database settings used to build a PostgreSQL connection URL. |
| [tests.unit.config.test_unique](modules/tests.unit.config.test_unique.md) | 145 | Verify reservations shared by settings and independently parsed rune documents. |
| [tests.unit.domain.sandbox.paths.test_grants](modules/tests.unit.domain.sandbox.paths.test_grants.md) | 98 | Verify that grant edits produce isolated settings candidates. |
| [tests.unit.domain.sandbox.paths.test_guard](modules/tests.unit.domain.sandbox.paths.test_guard.md) | 118 | Verify the active path profile grants only explicit access. |
| [tests.unit.domain.sandbox.test_execution](modules/tests.unit.domain.sandbox.test_execution.md) | 58 | Verify early denial at the boundary between approved jobs and the launcher. |
| [tests.unit.system.test_file_preview](modules/tests.unit.system.test_file_preview.md) | 31 | Verify that Nexus authorizes the opened file before reading from its handle. |
| [tests.unit.system.test_paths](modules/tests.unit.system.test_paths.md) | 42 | Verify current-user roots and the Codex layout on the native platform. |
| [tests.unit.system.test_processes](modules/tests.unit.system.test_processes.md) | 108 | Verify native catalog launch, output bounds, and process-group cleanup. |
| [tests.unit.test_app_import](modules/tests.unit.test_app_import.md) | 19 | Check the app factory's import boundary. |

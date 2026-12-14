# `lychd.config.db`

File: `src/backend/lychd/config/db.py` (185 lines) · group: source

> Validate PostgreSQL settings and build the optional async SQLAlchemy configuration.

## Imports

Internal: `lychd.config.constants`, `lychd.config.constants.APP_NAME`

External packages: `advanced_alchemy`, `litestar`, `pathlib`, `pydantic`, `sqlalchemy`, `typing`

Imported lazily (inside a function or `TYPE_CHECKING`): `advanced_alchemy`, `litestar`, `sqlalchemy`

Imported by: `lychd.config.server`, `lychd.server.plugins`, `tests.integration.config.test_migrations`, `tests.unit.config.test_db`, `tests.unit.config.test_unique`

## Symbols

### variable `MIGRATIONS_DIR` · line 16

id: `lychd.config.db.MIGRATIONS_DIR`

- reads by: `lychd.config.db.build_database_config`

### class `DatabaseSettings(BaseModel)` · line 19

id: `lychd.config.db.DatabaseSettings`

PostgreSQL connection and pool settings from [server.database].

- inherits: `pydantic.BaseModel`
- calls: `pydantic.ConfigDict`, `pydantic.Field`
- reads: `typing.Literal`
- annotated as by: `lychd.config.db.build_database_config::settings`, `lychd.config.server.ServerSettings.database`
- reads by: `lychd.config.server.ServerSettings`
- instantiates by: `tests.integration.config.test_migrations.test_postgres_upgrade_creates_queue_schema`, `tests.unit.config.test_db.test_database_url_enables_postgres_without_a_profile`, `tests.unit.config.test_unique.test_remote_and_unspecified_ports_do_not_reserve_a_listener`

### field `model_config` · line 22

id: `lychd.config.db.DatabaseSettings.model_config`


### field `profile: Literal['memory', 'postgres'] | None` · line 24

id: `lychd.config.db.DatabaseSettings.profile`

- reads by: `lychd.config.db.build_database_config`
- writes by: `tests.integration.test_app.test_failure_response_and_error_log`, `tests.integration.test_app.test_memory_profile_skips_database_and_queue`, `tests.integration.test_app.test_postgres_queue_shares_database_with_external_worker`

### field `url: str | None` · line 31

id: `lychd.config.db.DatabaseSettings.url`

- reads by: `lychd.config.db.build_database_config`

### field `host: str` · line 36

id: `lychd.config.db.DatabaseSettings.host`

- reads by: `lychd.config.db.build_database_config`

### field `port: int` · line 37

id: `lychd.config.db.DatabaseSettings.port`

- reads by: `lychd.config.db.build_database_config`

### field `user: str` · line 38

id: `lychd.config.db.DatabaseSettings.user`

- reads by: `lychd.config.db.build_database_config`

### field `database: str` · line 39

id: `lychd.config.db.DatabaseSettings.database`

- reads by: `lychd.config.db.build_database_config`

### field `image: str` · line 40

id: `lychd.config.db.DatabaseSettings.image`


### field `password_secret: str` · line 43

id: `lychd.config.db.DatabaseSettings.password_secret`


### field `password: str | None` · line 47

id: `lychd.config.db.DatabaseSettings.password`

- reads by: `lychd.config.db.build_database_config`

### field `echo: bool` · line 49

id: `lychd.config.db.DatabaseSettings.echo`

- reads by: `lychd.config.db.build_database_config`

### field `echo_pool: bool | Literal['debug']` · line 50

id: `lychd.config.db.DatabaseSettings.echo_pool`

- reads by: `lychd.config.db.build_database_config`

### field `pool_size: int` · line 54

id: `lychd.config.db.DatabaseSettings.pool_size`

- reads by: `lychd.config.db.build_database_config`

### field `max_overflow: int` · line 57

id: `lychd.config.db.DatabaseSettings.max_overflow`

- reads by: `lychd.config.db.build_database_config`

### field `pool_timeout: int` · line 62

id: `lychd.config.db.DatabaseSettings.pool_timeout`

- reads by: `lychd.config.db.build_database_config`

### field `pool_recycle: int` · line 63

id: `lychd.config.db.DatabaseSettings.pool_recycle`

- reads by: `lychd.config.db.build_database_config`

### field `pool_pre_ping: bool` · line 68

id: `lychd.config.db.DatabaseSettings.pool_pre_ping`

- reads by: `lychd.config.db.build_database_config`

### field `pool_use_lifo: bool` · line 69

id: `lychd.config.db.DatabaseSettings.pool_use_lifo`

- reads by: `lychd.config.db.build_database_config`

### def `build_database_config(settings: DatabaseSettings) -> SQLAlchemyAsyncConfig | None` · line 73

id: `lychd.config.db.build_database_config`

Build database configuration without opening a connection.

- calls: `advanced_alchemy.extensions.litestar.AlembicAsyncConfig`, `advanced_alchemy.extensions.litestar.AsyncSessionConfig`, `advanced_alchemy.extensions.litestar.EngineConfig`, `advanced_alchemy.extensions.litestar.SQLAlchemyAsyncConfig`, `sqlalchemy.engine.URL.create`, `lychd.config.db._asyncpg_url`
- reads: `litestar.serialization.decode_json`, `lychd.config.constants.APP_NAME`, `lychd.config.db.DatabaseSettings.database`, `lychd.config.db.DatabaseSettings.echo`, `lychd.config.db.DatabaseSettings.echo_pool`, `lychd.config.db.DatabaseSettings.host`, `lychd.config.db.DatabaseSettings.max_overflow`, `lychd.config.db.DatabaseSettings.password`, `lychd.config.db.DatabaseSettings.pool_pre_ping`, `lychd.config.db.DatabaseSettings.pool_recycle`, `lychd.config.db.DatabaseSettings.pool_size`, `lychd.config.db.DatabaseSettings.pool_timeout`, `lychd.config.db.DatabaseSettings.pool_use_lifo`, `lychd.config.db.DatabaseSettings.port`, `lychd.config.db.DatabaseSettings.profile`, `lychd.config.db.DatabaseSettings.url`, `lychd.config.db.DatabaseSettings.user`, `lychd.config.db.MIGRATIONS_DIR`, `lychd.config.db._encode_json`
- calls by: `lychd.server.plugins.build_plugins`, `tests.integration.config.test_migrations.test_postgres_upgrade_creates_queue_schema`, `tests.unit.config.test_db.test_database_url_enables_postgres_without_a_profile`
- parameters: `settings` (DatabaseSettings)
- local variables: `url`

### def `_asyncpg_url(value: str) -> URL` · line 145

id: `lychd.config.db._asyncpg_url`

Normalize a PostgreSQL connection URL to the asyncpg driver.

- calls: `sqlalchemy.engine.make_url`
- reads: `sqlalchemy.exc.ArgumentError`
- calls by: `lychd.config.db.build_database_config`
- parameters: `value` (str)
- local variables: `message`, `url`

### def `_encode_json(value: Any) -> str` · line 173

id: `lychd.config.db._encode_json`

Serialize a supported value as JSON text for asyncpg.

- calls: `litestar.serialization.encode_json`
- reads by: `lychd.config.db.build_database_config`
- parameters: `value` (Any)

## Call graph (internal only, first 60 edges)

```mermaid
flowchart LR
  n0["build_database_config"] -->|calls| n1["config.db._asyncpg_url"]
```

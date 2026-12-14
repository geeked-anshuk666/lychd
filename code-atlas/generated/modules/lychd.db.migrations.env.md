# `lychd.db.migrations.env`

File: `src/backend/lychd/db/migrations/env.py` (48 lines) · group: source

> Run Alembic migrations with the engine and metadata supplied by Advanced Alchemy.

## Imports

Internal: none

External packages: `advanced_alchemy`, `alembic`, `asyncio`, `sqlalchemy`, `typing`

Imported lazily (inside a function or `TYPE_CHECKING`): none

Imported by: nobody

## Symbols

### variable `config` · line 12

id: `lychd.db.migrations.env.config`

- reads by: `lychd.db.migrations.env.run_migrations`, `lychd.db.migrations.env.run_migrations_online`

### def `run_migrations(connection: Connection | None=None) -> None` · line 15

id: `lychd.db.migrations.env.run_migrations`

Run revisions against an open connection or write SQL in offline mode.

- calls: `advanced_alchemy.base.metadata_registry.get`, `alembic.context.begin_transaction`, `alembic.context.configure`, `alembic.context.run_migrations`
- reads: `lychd.db.migrations.env.config`
- calls by: `lychd.db.migrations.env`
- reads by: `lychd.db.migrations.env.run_migrations_online`
- parameters: `connection` (Connection | None)

### def `run_migrations_online() -> None` · line 35

id: `lychd.db.migrations.env.run_migrations_online`

Run migrations through the async engine and dispose it even when a migration fails.

- calls: `typing.cast`
- reads: `lychd.db.migrations.env.config`, `lychd.db.migrations.env.run_migrations`
- calls by: `lychd.db.migrations.env`
- local variables: `connection`, `engine`

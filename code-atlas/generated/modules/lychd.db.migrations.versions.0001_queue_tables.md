# `lychd.db.migrations.versions.0001_queue_tables`

File: `src/backend/lychd/db/migrations/versions/0001_queue_tables.py` (137 lines) · group: source

> Create the PostgreSQL tables used by litestar-queues 0.16.2.

## Imports

Internal: none

External packages: `alembic`, `sqlalchemy`

Imported lazily (inside a function or `TYPE_CHECKING`): none

Imported by: nobody

## Symbols

### variable `revision` · line 7

id: `lychd.db.migrations.versions.0001_queue_tables.revision`


### variable `down_revision` · line 8

id: `lychd.db.migrations.versions.0001_queue_tables.down_revision`


### variable `branch_labels` · line 9

id: `lychd.db.migrations.versions.0001_queue_tables.branch_labels`


### variable `depends_on` · line 10

id: `lychd.db.migrations.versions.0001_queue_tables.depends_on`


### def `upgrade() -> None` · line 13

id: `lychd.db.migrations.versions.0001_queue_tables.upgrade`

Create the queue tables, constraints and worker lookup indexes.

- calls: `alembic.op.create_index`, `alembic.op.create_table`, `sqlalchemy.Column`, `sqlalchemy.DateTime`, `sqlalchemy.Float`, `sqlalchemy.Integer`, `sqlalchemy.PrimaryKeyConstraint`, `sqlalchemy.String`, `sqlalchemy.Text`, `sqlalchemy.UniqueConstraint`, `sqlalchemy.Uuid`, `sqlalchemy.dialects.postgresql.JSONB`

### def `downgrade() -> None` · line 132

id: `lychd.db.migrations.versions.0001_queue_tables.downgrade`

Drop the queue tables and their indexes.

- calls: `alembic.op.drop_table`

# `tests.unit.config.test_db`

File: `src/backend/tests/unit/config/test_db.py` (14 lines) · group: test

> Verify the database settings used to build a PostgreSQL connection URL.

## Imports

Internal: `lychd.config.db`, `lychd.config.db.DatabaseSettings`, `lychd.config.db.build_database_config`

External packages: `pytest`

Imported lazily (inside a function or `TYPE_CHECKING`): none

Imported by: nobody

## Symbols

### def `test_database_url_enables_postgres_without_a_profile() -> None` · line 9

id: `tests.unit.config.test_db.test_database_url_enables_postgres_without_a_profile`

Select asyncpg and preserve the destination from the supplied URL.

- decorated by: `pytest.mark.unit`
- instantiates: `lychd.config.db.DatabaseSettings`
- calls: `lychd.config.db.build_database_config`
- local variables: `config`

## Call graph (internal only, first 60 edges)

```mermaid
flowchart LR
  n0["test_database_url_enables_postgres_without_a_profile"] -->|instantiates| n1["config.db.DatabaseSettings"]
  n0["test_database_url_enables_postgres_without_a_profile"] -->|calls| n2["config.db.build_database_config"]
```

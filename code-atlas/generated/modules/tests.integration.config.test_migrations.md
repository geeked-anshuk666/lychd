# `tests.integration.config.test_migrations`

File: `src/backend/tests/integration/config/test_migrations.py` (36 lines) · group: test

> Exercise the bundled Alembic environment.

## Imports

Internal: `lychd.config.db`, `lychd.config.db.DatabaseSettings`, `lychd.config.db.build_database_config`

External packages: `advanced_alchemy`, `pathlib`, `pytest`

Imported lazily (inside a function or `TYPE_CHECKING`): none

Imported by: nobody

## Symbols

### def `test_postgres_upgrade_creates_queue_schema(tmp_path: Path, monkeypatch: pytest.MonkeyPatch, capsys: pytest.CaptureFixture[str]) -> None` · line 12

id: `tests.integration.config.test_migrations.test_postgres_upgrade_creates_queue_schema`

Generate the bundled PostgreSQL upgrade from outside the repository.

- decorated by: `pytest.mark.integration`
- instantiates: `lychd.config.db.DatabaseSettings`
- calls: `advanced_alchemy.alembic.commands.AlembicCommands`, `lychd.config.db.build_database_config`
- parameters: `capsys` (pytest.CaptureFixture[str]), `monkeypatch` (pytest.MonkeyPatch), `tmp_path` (Path)
- local variables: `config`, `sql`, `table`

## Call graph (internal only, first 60 edges)

```mermaid
flowchart LR
  n0["test_postgres_upgrade_creates_queue_schema"] -->|instantiates| n1["config.db.DatabaseSettings"]
  n0["test_postgres_upgrade_creates_queue_schema"] -->|calls| n2["config.db.build_database_config"]
```

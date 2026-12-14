# `lychd.config.toml`

File: `src/backend/lychd/config/toml.py` (33 lines) · group: source

> Use staged_toml to validate a proposed TOML file before publishing it atomically.

## Imports

Internal: none

External packages: `collections`, `contextlib`, `pathlib`, `tempfile`

Imported lazily (inside a function or `TYPE_CHECKING`): none

Imported by: `lychd.config.settings`

## Symbols

### def `staged_toml(target: Path, toml_text: str) -> Generator[Path]` · line 12

id: `lychd.config.toml.staged_toml`

Stage UTF-8 TOML and replace the target when the caller's block succeeds.

- decorated by: `contextlib.contextmanager`
- calls: `contextlib.ExitStack`, `pathlib.Path`, `tempfile.NamedTemporaryFile`
- calls by: `lychd.config.settings.save_settings`
- parameters: `target` (Path), `toml_text` (str)
- local variables: `cleanup`, `staged`, `temporary`

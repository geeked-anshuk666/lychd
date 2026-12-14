# `lychd.domain.altar.nexus.sandbox.paths.schemas`

File: `src/backend/lychd/domain/altar/nexus/sandbox/paths/schemas.py` (11 lines) · group: source

> Describe configured source roots in the Nexus Paths response.

## Imports

Internal: none

External packages: `dataclasses`

Imported lazily (inside a function or `TYPE_CHECKING`): none

Imported by: `lychd.domain.altar.nexus.sandbox.paths.controllers`

## Symbols

### class `PathsView` · line 7

id: `lychd.domain.altar.nexus.sandbox.paths.schemas.PathsView`

Configured source paths, grouped by the requested access mode.

- decorated by: `dataclasses.dataclass`
- annotated as by: `lychd.domain.altar.nexus.sandbox.paths.controllers.build_paths_routes.paths`
- instantiates by: `lychd.domain.altar.nexus.sandbox.paths.controllers.build_paths_routes.paths`

### field `read_only: tuple[str, ...]` · line 10

id: `lychd.domain.altar.nexus.sandbox.paths.schemas.PathsView.read_only`


### field `read_write: tuple[str, ...]` · line 11

id: `lychd.domain.altar.nexus.sandbox.paths.schemas.PathsView.read_write`


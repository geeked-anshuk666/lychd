# `lychd.domain.altar.nexus.sandbox.paths.controllers`

File: `src/backend/lychd/domain/altar/nexus/sandbox/paths/controllers.py` (89 lines) · group: source

> Register the Nexus Paths settings and directory picker routes.

## Imports

Internal: `lychd.config.settings`, `lychd.config.settings.LychdSettings`, `lychd.domain.altar.nexus.sandbox.paths.schemas`, `lychd.domain.altar.nexus.sandbox.paths.schemas.PathsView`, `lychd.domain.altar.nexus.security`, `lychd.domain.altar.nexus.security.NEXUS_OPERATOR_SCHEME`, `lychd.domain.altar.nexus.security.require_bearer`, `lychd.system.browse`, `lychd.system.browse.FolderListing`, `lychd.system.browse.list_folder`

External packages: `litestar`, `pydantic`, `typing`

Imported lazily (inside a function or `TYPE_CHECKING`): `litestar`, `pydantic`, `lychd.config.settings`, `lychd.config.settings.LychdSettings`

Imported by: `lychd.server.core`

## Symbols

### def `build_paths_routes(settings: LychdSettings, token: SecretStr | None) -> tuple[HTTPRouteHandler, ...]` · line 22

id: `lychd.domain.altar.nexus.sandbox.paths.controllers.build_paths_routes`

Register read-only operator views using the current application settings.

- calls: `lychd.domain.altar.nexus.security.require_bearer`
- reads: `lychd.domain.altar.nexus.sandbox.paths.controllers.build_paths_routes.browse`, `lychd.domain.altar.nexus.sandbox.paths.controllers.build_paths_routes.paths`
- calls by: `lychd.server.core.AppInit.on_app_init`
- parameters: `settings` (LychdSettings), `token` (SecretStr | None)
- local variables: `guard`

### def `paths() -> PathsView` · line 42

id: `lychd.domain.altar.nexus.sandbox.paths.controllers.build_paths_routes.paths`

Show the configured library and workspace roots.

- decorated by: `litestar.get`
- instantiates: `lychd.domain.altar.nexus.sandbox.paths.schemas.PathsView`
- annotated as: `lychd.domain.altar.nexus.sandbox.paths.schemas.PathsView`
- reads by: `lychd.domain.altar.nexus.sandbox.paths.controllers.build_paths_routes`

### def `browse(path: Annotated[str, QueryParameter(description='Absolute or home-relative directory on the server.')]='~', *, hidden: Annotated[bool, QueryParameter(description='Include names that begin with a dot.')]=False) -> FolderListing` · line 59

id: `lychd.domain.altar.nexus.sandbox.paths.controllers.build_paths_routes.browse`

List visible directory entries for the authorized operator.

- decorated by: `litestar.get`
- calls: `litestar.exceptions.ValidationException`, `lychd.system.browse.list_folder`
- reads: `litestar.exceptions.NotFoundException`, `litestar.exceptions.PermissionDeniedException`
- annotated as: `lychd.system.browse.FolderListing`
- reads by: `lychd.domain.altar.nexus.sandbox.paths.controllers.build_paths_routes`
- parameters: `hidden` (Annotated[bool, QueryParameter(description='Include names that begin with a dot.')]), `path` (Annotated[str, QueryParameter(description='Absolute or home-relative directory on the server.')])

## Call graph (internal only, first 60 edges)

```mermaid
flowchart LR
  n0["build_paths_routes"] -->|calls| n1["domain.altar.nexus.security.require_bearer"]
  n2["build_paths_routes.paths"] -->|instantiates| n3["domain.altar.nexus.sandbox.paths.schemas.PathsView"]
  n4["build_paths_routes.browse"] -->|calls| n5["system.browse.list_folder"]
```

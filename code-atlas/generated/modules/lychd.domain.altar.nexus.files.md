# `lychd.domain.altar.nexus.files`

File: `src/backend/lychd/domain/altar/nexus/files.py` (113 lines) · group: source

> Build the token-protected Nexus file preview route from this instance's operator grants.

## Imports

Internal: `lychd.config.server`, `lychd.config.server.WebSettings`, `lychd.config.settings`, `lychd.config.settings.LychdSettings`, `lychd.domain.altar.nexus.security`, `lychd.domain.altar.nexus.security.NEXUS_SECURITY_SCHEME`, `lychd.domain.altar.nexus.security.require_bearer`, `lychd.system.file_preview`, `lychd.system.file_preview.read_preview`

External packages: `dataclasses`, `http`, `litestar`, `pathlib`, `typing`

Imported lazily (inside a function or `TYPE_CHECKING`): `litestar`, `lychd.config.server`, `lychd.config.server.WebSettings`, `lychd.config.settings`, `lychd.config.settings.LychdSettings`

Imported by: `lychd.server.core`

## Symbols

### class `FilePreview` · line 31

id: `lychd.domain.altar.nexus.files.FilePreview`

UTF-8 contents of one authorized regular file, up to 64 KiB.

- decorated by: `dataclasses.dataclass`
- annotated as by: `lychd.domain.altar.nexus.files.build_nexus_file_route.read_file`
- instantiates by: `lychd.domain.altar.nexus.files.build_nexus_file_route.read_file`

### field `text: str` · line 34

id: `lychd.domain.altar.nexus.files.FilePreview.text`


### class `FilePreviewProblem(TypedDict)` · line 37

id: `lychd.domain.altar.nexus.files.FilePreviewProblem`

Public fields returned by the application's Problem Details handler.

- inherits: `typing.TypedDict`

### field `status: int` · line 40

id: `lychd.domain.altar.nexus.files.FilePreviewProblem.status`


### field `title: str` · line 41

id: `lychd.domain.altar.nexus.files.FilePreviewProblem.title`


### field `detail: str` · line 42

id: `lychd.domain.altar.nexus.files.FilePreviewProblem.detail`


### def `build_nexus_file_route(settings: LychdSettings, web: WebSettings) -> HTTPRouteHandler` · line 45

id: `lychd.domain.altar.nexus.files.build_nexus_file_route`

Build the Nexus read operation with this application's approved roots and token.

- reads: `lychd.config.settings.LychdSettings.library_sources`, `lychd.config.settings.LychdSettings.work_sources`, `lychd.domain.altar.nexus.files.build_nexus_file_route.read_file`
- calls by: `lychd.server.core.AppInit.on_app_init`
- parameters: `settings` (LychdSettings), `web` (WebSettings)
- local variables: `root`, `roots`

### def `read_file(path: Annotated[str, QueryParameter(description='Absolute file path under an approved root.')]) -> FilePreview` · line 83

id: `lychd.domain.altar.nexus.files.build_nexus_file_route.read_file`

Read a file for the operator's Altar preview.

- decorated by: `litestar.get`
- instantiates: `lychd.domain.altar.nexus.files.FilePreview`
- calls: `litestar.exceptions.HTTPException`, `litestar.exceptions.http_exceptions.RequestEntityTooLarge`, `pathlib.Path`, `lychd.system.file_preview.read_preview`
- reads: `http.HTTPStatus.UNSUPPORTED_MEDIA_TYPE`, `litestar.exceptions.NotFoundException`, `litestar.exceptions.PermissionDeniedException`
- annotated as: `lychd.domain.altar.nexus.files.FilePreview`
- reads by: `lychd.domain.altar.nexus.files.build_nexus_file_route`
- parameters: `path` (Annotated[str, QueryParameter(description='Absolute file path under an approved root.')])

## Call graph (internal only, first 60 edges)

```mermaid
flowchart LR
  n0["build_nexus_file_route.read_file"] -->|instantiates| n1["domain.altar.nexus.files.FilePreview"]
  n0["build_nexus_file_route.read_file"] -->|calls| n2["system.file_preview.read_preview"]
```

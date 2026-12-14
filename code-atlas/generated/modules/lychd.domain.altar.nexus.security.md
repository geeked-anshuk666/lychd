# `lychd.domain.altar.nexus.security`

File: `src/backend/lychd/domain/altar/nexus/security.py` (58 lines) · group: source

> Build guards for the separately configured Nexus bearer credentials.

## Imports

Internal: none

External packages: `collections`, `hmac`, `litestar`, `pydantic`, `typing`

Imported lazily (inside a function or `TYPE_CHECKING`): `collections`, `litestar`, `pydantic`

Imported by: `lychd.domain.altar.nexus.files`, `lychd.domain.altar.nexus.sandbox.execution.controllers`, `lychd.domain.altar.nexus.sandbox.paths.controllers`, `lychd.server.core`

## Symbols

### variable `NEXUS_SECURITY_SCHEME: Final` · line 19

id: `lychd.domain.altar.nexus.security.NEXUS_SECURITY_SCHEME`

- reads by: `lychd.domain.altar.nexus.security`

### variable `NEXUS_OPERATOR_SCHEME: Final` · line 20

id: `lychd.domain.altar.nexus.security.NEXUS_OPERATOR_SCHEME`

- reads by: `lychd.domain.altar.nexus.security`

### variable `NEXUS_SCHEMES: Final` · line 21

id: `lychd.domain.altar.nexus.security.NEXUS_SCHEMES`

- reads by: `lychd.server.core.AppInit.on_app_init`

### def `require_bearer(expected: SecretStr | None) -> NexusGuard` · line 30

id: `lychd.domain.altar.nexus.security.require_bearer`

Require the credential assigned to this operation.

- reads: `lychd.domain.altar.nexus.security.require_bearer.guard`
- calls by: `lychd.domain.altar.nexus.sandbox.paths.controllers.build_paths_routes`
- parameters: `expected` (SecretStr | None)

### def `guard(connection: ASGIConnection[object, object, object, State], _handler: BaseRouteHandler) -> None` · line 40

id: `lychd.domain.altar.nexus.security.require_bearer.guard`

Check the Authorization header before processing a request.

- calls: `hmac.compare_digest`, `litestar.exceptions.NotAuthorizedException`
- reads by: `lychd.domain.altar.nexus.security.require_bearer`
- parameters: `_handler` (BaseRouteHandler), `connection` (ASGIConnection[object, object, object, State])
- local variables: `_`, `scheme`, `value`

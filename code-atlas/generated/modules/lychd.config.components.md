# `lychd.config.components`

File: `src/backend/lychd/config/components.py` (50 lines) · group: source

> Build Litestar CORS and CSRF middleware from web settings.

## Imports

Internal: `lychd.config.logging`, `lychd.config.logging.build_structlog_config`, `lychd.config.server`, `lychd.config.server.WebSettings`

External packages: `litestar`, `typing`

Imported lazily (inside a function or `TYPE_CHECKING`): `litestar`, `lychd.config.server`, `lychd.config.server.WebSettings`

Imported by: `lychd.server.core`

## Symbols

### variable `__all__` · line 15

id: `lychd.config.components.__all__`


### def `build_cors_config(settings: WebSettings) -> CORSConfig` · line 18

id: `lychd.config.components.build_cors_config`

Configure CORS from the allowed origins.

- calls: `litestar.config.cors.CORSConfig`
- reads: `lychd.config.server.WebSettings.allowed_cors_origins`
- calls by: `lychd.server.core.AppInit.on_app_init`
- parameters: `settings` (WebSettings)

### def `build_csrf_config(settings: WebSettings) -> CSRFConfig | None` · line 32

id: `lychd.config.components.build_csrf_config`

Configure CSRF when a secret key is available.

- calls: `litestar.config.csrf.CSRFConfig`, `lychd.config.server.WebSettings.secret_key`
- reads: `lychd.config.server.WebSettings.csrf_cookie_name`, `lychd.config.server.WebSettings.csrf_cookie_secure`, `lychd.config.server.WebSettings.secret_key`
- calls by: `lychd.server.core.AppInit.on_app_init`
- parameters: `settings` (WebSettings)

## Call graph (internal only, first 60 edges)

```mermaid
flowchart LR
  n0["build_csrf_config"] -->|calls| n1["config.server.WebSettings.secret_key"]
```

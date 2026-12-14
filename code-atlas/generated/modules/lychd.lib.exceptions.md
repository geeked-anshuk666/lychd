# `lychd.lib.exceptions`

File: `src/backend/lychd/lib/exceptions.py` (74 lines) · group: source

> Configure Problem Details responses and classify errors for HTTP exception logging.

## Imports

Internal: none

External packages: `advanced_alchemy`, `http`, `litestar`

Imported lazily (inside a function or `TYPE_CHECKING`): none

Imported by: `lychd.lib.log`, `lychd.server.plugins`

## Symbols

### def `build_problem_details_config(*, debug: bool) -> ProblemDetailsConfig` · line 10

id: `lychd.lib.exceptions.build_problem_details_config`

Register HTTP and repository error conversions for the server.

- calls: `litestar.plugins.problem_details.ProblemDetailsConfig`
- reads: `advanced_alchemy.exceptions.IntegrityError`, `advanced_alchemy.exceptions.NotFoundError`, `litestar.exceptions.HTTPException`, `litestar.plugins.problem_details.ProblemDetailsException`, `lychd.lib.exceptions.to_problem_details`
- calls by: `lychd.server.plugins.build_plugins`
- parameters: `debug` (bool)
- local variables: `handled`

### def `get_error_status(error: BaseException) -> int` · line 28

id: `lychd.lib.exceptions.get_error_status`

Select the HTTP status used for the response and for exception logging.

- reads: `advanced_alchemy.exceptions.IntegrityError`, `advanced_alchemy.exceptions.NotFoundError`, `http.HTTPStatus.CONFLICT`, `http.HTTPStatus.INTERNAL_SERVER_ERROR`, `http.HTTPStatus.NOT_FOUND`, `litestar.exceptions.HTTPException`
- calls by: `lychd.lib.exceptions.to_problem_details`, `lychd.lib.log.log_server_error`
- parameters: `error` (BaseException)

### def `to_problem_details(error: Exception) -> ProblemDetailsException` · line 46

id: `lychd.lib.exceptions.to_problem_details`

Format an exception for the HTTP client, preserving public HTTP details and headers.

- calls: `http.HTTPStatus`, `litestar.plugins.problem_details.ProblemDetailsException`, `lychd.lib.exceptions.get_error_status`
- reads: `http.HTTPStatus.INTERNAL_SERVER_ERROR`, `litestar.exceptions.HTTPException`, `litestar.plugins.problem_details.ProblemDetailsException`
- reads by: `lychd.lib.exceptions.build_problem_details_config`
- parameters: `error` (Exception)
- local variables: `status`, `title`

## Call graph (internal only, first 60 edges)

```mermaid
flowchart LR
  n0["to_problem_details"] -->|calls| n1["lib.exceptions.get_error_status"]
```

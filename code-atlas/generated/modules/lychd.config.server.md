# `lychd.config.server`

File: `src/backend/lychd/config/server.py` (86 lines) · group: source

> Define the settings for the [server] table and its web, logging, and jobs sections.

## Imports

Internal: `lychd.config.constants`, `lychd.config.constants.APP_NAME`, `lychd.config.constants.DEFAULT_SERVER_HOST`, `lychd.config.constants.DEFAULT_SERVER_PORT`, `lychd.config.db`, `lychd.config.db.DatabaseSettings`, `lychd.config.jobs`, `lychd.config.jobs.ServerJobsSettings`, `lychd.config.unique`, `lychd.config.unique.HOST_PORT`

External packages: `litestar`, `pydantic`, `typing`

Imported lazily (inside a function or `TYPE_CHECKING`): none

Imported by: `lychd.config.components`, `lychd.config.logging`, `lychd.config.settings`, `lychd.domain.altar.nexus.files`, `lychd.server.core`, `lychd.server.plugins`, `tests.integration.nexus.test_nexus_sandbox`, `tests.integration.test_app`, `tests.unit.config.test_unique`

## Symbols

### class `WebSettings(BaseModel)` · line 14

id: `lychd.config.server.WebSettings`

Web application metadata, CORS origins, and CSRF options.

- inherits: `pydantic.BaseModel`
- calls: `pydantic.Field`
- reads: `pydantic.SecretStr`, `lychd.config.constants.APP_NAME`
- annotated as by: `lychd.config.components.build_cors_config::settings`, `lychd.config.components.build_csrf_config::settings`, `lychd.config.server.ServerSettings.web`, `lychd.domain.altar.nexus.files.build_nexus_file_route::web`
- reads by: `lychd.config.server.ServerSettings`

### field `name: str` · line 17

id: `lychd.config.server.WebSettings.name`


### field `debug: bool` · line 18

id: `lychd.config.server.WebSettings.debug`

- reads by: `lychd.server.plugins.build_plugins`
- writes by: `tests.integration.test_app.test_unexpected_error_debug_response`

### field `image: str` · line 19

id: `lychd.config.server.WebSettings.image`


### field `url: str` · line 23

id: `lychd.config.server.WebSettings.url`


### field `allowed_cors_origins: list[str]` · line 24

id: `lychd.config.server.WebSettings.allowed_cors_origins`

- reads by: `lychd.config.components.build_cors_config`

### field `secret_key_secret: str` · line 25

id: `lychd.config.server.WebSettings.secret_key_secret`


### field `secret_key: SecretStr | None` · line 29

id: `lychd.config.server.WebSettings.secret_key`

- calls by: `lychd.config.components.build_csrf_config`
- reads by: `lychd.config.components.build_csrf_config`

### field `csrf_cookie_name: str` · line 36

id: `lychd.config.server.WebSettings.csrf_cookie_name`

- reads by: `lychd.config.components.build_csrf_config`, `lychd.server.plugins.build_plugins`
- writes by: `tests.integration.test_app.test_http_logs_mask_tokens`

### field `csrf_cookie_secure: bool` · line 37

id: `lychd.config.server.WebSettings.csrf_cookie_secure`

- reads by: `lychd.config.components.build_csrf_config`

### field `nexus_read_token: SecretStr | None` · line 38

id: `lychd.config.server.WebSettings.nexus_read_token`

- writes by: `tests.integration.nexus.test_nexus_sandbox.test_sandbox_routes_report_settings_and_require_operator`, `tests.integration.test_app.test_file_preview_is_private_in_http_logs`

### field `nexus_operator_token: SecretStr | None` · line 45

id: `lychd.config.server.WebSettings.nexus_operator_token`

- writes by: `tests.integration.nexus.test_nexus_sandbox.test_picker_lists_metadata_and_maps_input_errors`, `tests.integration.nexus.test_nexus_sandbox.test_sandbox_routes_report_settings_and_require_operator`

### class `LoggingSettings(BaseModel)` · line 54

id: `lychd.config.server.LoggingSettings`

Log levels, output format, and fields extracted from requests and responses.

- inherits: `pydantic.BaseModel`
- calls: `pydantic.Field`
- reads: `litestar.data_extractors.RequestExtractorField`, `litestar.data_extractors.ResponseExtractorField`, `typing.Literal`
- annotated as by: `lychd.config.logging._build_logging_config::settings`, `lychd.config.logging.build_structlog_config::settings`, `lychd.config.server.ServerSettings.logging`
- reads by: `lychd.config.server.ServerSettings`

### field `level: Literal['DEBUG', 'INFO', 'WARNING', 'ERROR']` · line 57

id: `lychd.config.server.LoggingSettings.level`

- reads by: `lychd.config.logging._build_logging_config`

### field `json_format: bool | None` · line 58

id: `lychd.config.server.LoggingSettings.json_format`

- reads by: `lychd.config.logging.build_structlog_config`

### field `request_fields: list[RequestExtractorField]` · line 62

id: `lychd.config.server.LoggingSettings.request_fields`

- reads by: `lychd.config.logging.build_structlog_config`
- writes by: `tests.integration.test_app.test_http_logs_mask_tokens`

### field `response_fields: list[ResponseExtractorField]` · line 65

id: `lychd.config.server.LoggingSettings.response_fields`

- reads by: `lychd.config.logging.build_structlog_config`
- writes by: `tests.integration.test_app.test_file_preview_is_private_in_http_logs`, `tests.integration.test_app.test_http_logs_mask_tokens`

### field `sqlalchemy_level: int` · line 66

id: `lychd.config.server.LoggingSettings.sqlalchemy_level`

- reads by: `lychd.config.logging._build_logging_config`

### field `queues_level: int` · line 70

id: `lychd.config.server.LoggingSettings.queues_level`

- reads by: `lychd.config.logging._build_logging_config`

### field `granian_level: int` · line 71

id: `lychd.config.server.LoggingSettings.granian_level`

- reads by: `lychd.config.logging._build_logging_config`

### field `pydantic_ai_level: int` · line 72

id: `lychd.config.server.LoggingSettings.pydantic_ai_level`

- reads by: `lychd.config.logging._build_logging_config`

### class `ServerSettings(BaseModel)` · line 75

id: `lychd.config.server.ServerSettings`

Server listener, worker process options, and application component settings.

- inherits: `pydantic.BaseModel`
- calls: `pydantic.Field`
- reads: `typing.Annotated`, `lychd.config.constants.DEFAULT_SERVER_HOST`, `lychd.config.constants.DEFAULT_SERVER_PORT`, `lychd.config.db.DatabaseSettings`, `lychd.config.jobs.ServerJobsSettings`, `lychd.config.server.LoggingSettings`, `lychd.config.server.WebSettings`, `lychd.config.unique.HOST_PORT`
- reads by: `lychd.config.settings._SettingsValues`
- annotated as by: `lychd.config.settings._SettingsValues.server`, `lychd.server.core.AppInit.__init__::settings`, `lychd.server.plugins.build_plugins::settings`, `tests.integration.test_app.server_settings`, `tests.integration.test_app.test_failure_response_and_error_log::server_settings`, `tests.integration.test_app.test_file_preview_is_private_in_http_logs::server_settings`, `tests.integration.test_app.test_http_logs_mask_tokens::server_settings`, `tests.integration.test_app.test_memory_profile_skips_database_and_queue::server_settings`, `tests.integration.test_app.test_postgres_queue_shares_database_with_external_worker::server_settings`, `tests.integration.test_app.test_unexpected_error_debug_response::server_settings`
- instantiates by: `tests.integration.nexus.test_nexus_sandbox.test_picker_lists_metadata_and_maps_input_errors`, `tests.integration.nexus.test_nexus_sandbox.test_sandbox_routes_report_settings_and_require_operator`, `tests.unit.config.test_unique.test_all_conflicting_local_ports_report_every_owner`, `tests.unit.config.test_unique.test_remote_and_unspecified_ports_do_not_reserve_a_listener`

### field `host: str` · line 78

id: `lychd.config.server.ServerSettings.host`


### field `port: Annotated[int, HOST_PORT]` · line 79

id: `lychd.config.server.ServerSettings.port`

- reads by: `tests.unit.config.test_unique.test_all_conflicting_local_ports_report_every_owner`

### field `reload: bool` · line 80

id: `lychd.config.server.ServerSettings.reload`


### field `workers: int` · line 81

id: `lychd.config.server.ServerSettings.workers`


### field `keep_alive: int` · line 82

id: `lychd.config.server.ServerSettings.keep_alive`


### field `database: DatabaseSettings` · line 83

id: `lychd.config.server.ServerSettings.database`

- annotated as: `lychd.config.db.DatabaseSettings`
- reads by: `lychd.server.plugins.build_plugins`

### field `web: WebSettings` · line 84

id: `lychd.config.server.ServerSettings.web`

- annotated as: `lychd.config.server.WebSettings`

### field `logging: LoggingSettings` · line 85

id: `lychd.config.server.ServerSettings.logging`

- annotated as: `lychd.config.server.LoggingSettings`
- reads by: `lychd.server.plugins.build_plugins`

### field `jobs: ServerJobsSettings` · line 86

id: `lychd.config.server.ServerSettings.jobs`

- annotated as: `lychd.config.jobs.ServerJobsSettings`
- reads by: `lychd.server.plugins.build_plugins`

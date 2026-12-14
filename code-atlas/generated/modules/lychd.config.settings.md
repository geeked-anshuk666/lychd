# `lychd.config.settings`

File: `src/backend/lychd/config/settings.py` (189 lines) · group: source

> Load LychD settings and validate changes before replacing the user's TOML file.

## Imports

Internal: `lychd.config.constants`, `lychd.config.constants.DEFAULT_SERVER_HOST`, `lychd.config.execution`, `lychd.config.execution.ExecutionSettings`, `lychd.config.server`, `lychd.config.server.ServerSettings`, `lychd.config.toml`, `lychd.config.toml.staged_toml`, `lychd.config.unique`, `lychd.config.unique.HOST_PORT`, `lychd.config.unique.validate_unique_fields`, `lychd.system.constants`, `lychd.system.constants.PATH_LYCHD_TOML`, `lychd.system.paths`, `lychd.system.paths.get_config_path`

External packages: `pathlib`, `pydantic`, `pydantic_settings`, `typing`

Imported lazily (inside a function or `TYPE_CHECKING`): none

Imported by: `lychd.app`, `lychd.domain.altar.nexus.files`, `lychd.domain.altar.nexus.sandbox.paths.controllers`, `lychd.domain.sandbox.paths.grants`, `lychd.server.core`, `tests.integration.config.conftest`, `tests.integration.config.test_settings`, `tests.integration.config.test_settings_save`, `tests.integration.nexus.test_files`, `tests.integration.nexus.test_nexus_sandbox`, `tests.integration.test_app`, `tests.unit.domain.sandbox.paths.test_grants`

## Symbols

### def `_models_mount(values: dict[str, object]) -> list[str]` · line 23

id: `lychd.config.settings._models_mount`

Build the default read-only models mount.

- reads by: `lychd.config.settings.LychdSettings`
- parameters: `values` (dict[str, object])

### class `LychdSettings(BaseModel)` · line 35

id: `lychd.config.settings.LychdSettings`

Local model storage and operator-selected workspace mounts.

- inherits: `pydantic.BaseModel`
- calls: `pathlib.Path.home`, `pydantic.ConfigDict`, `pydantic.Field`
- reads: `pathlib.Path`, `lychd.config.settings._models_mount`
- reads by: `lychd.config.settings._SettingsValues`
- annotated as by: `lychd.config.settings._SettingsValues.lychd`, `lychd.domain.altar.nexus.files.build_nexus_file_route::settings`, `lychd.domain.altar.nexus.sandbox.paths.controllers.build_paths_routes::settings`, `lychd.domain.sandbox.paths.grants._candidate`, `lychd.domain.sandbox.paths.grants._candidate::settings`, `lychd.domain.sandbox.paths.grants.share_path`, `lychd.domain.sandbox.paths.grants.share_path::settings`, `lychd.domain.sandbox.paths.grants.unshare_path`, `lychd.domain.sandbox.paths.grants.unshare_path::settings`, `lychd.server.core.AppInit.__init__::paths`
- instantiates by: `lychd.server.core.AppInit.on_app_init`, `tests.integration.nexus.test_nexus_sandbox.test_sandbox_routes_report_settings_and_require_operator`, `tests.unit.domain.sandbox.paths.test_grants.test_share_directory_changes_only_the_explicit_grant`, `tests.unit.domain.sandbox.paths.test_grants.test_share_rejects_non_directories_and_broad_grants`, `tests.unit.domain.sandbox.paths.test_grants.test_share_respects_write_protection`, `tests.unit.domain.sandbox.paths.test_grants.test_unshare_leaves_parent_child_and_unrelated_rules`

### field `model_config` · line 38

id: `lychd.config.settings.LychdSettings.model_config`


### field `models_dir: Path` · line 40

id: `lychd.config.settings.LychdSettings.models_dir`


### field `default_soulstone_mounts: list[str]` · line 41

id: `lychd.config.settings.LychdSettings.default_soulstone_mounts`


### field `library_sources: list[Path]` · line 45

id: `lychd.config.settings.LychdSettings.library_sources`

- reads by: `lychd.domain.altar.nexus.files.build_nexus_file_route`, `lychd.domain.sandbox.paths.grants._candidate`, `tests.unit.domain.sandbox.paths.test_grants.test_share_directory_changes_only_the_explicit_grant`, `tests.unit.domain.sandbox.paths.test_grants.test_unshare_leaves_parent_child_and_unrelated_rules`

### field `work_sources: list[Path]` · line 48

id: `lychd.config.settings.LychdSettings.work_sources`

- reads by: `lychd.domain.altar.nexus.files.build_nexus_file_route`, `lychd.domain.sandbox.paths.grants._candidate`, `tests.unit.domain.sandbox.paths.test_grants.test_share_directory_changes_only_the_explicit_grant`

### field `alliances: list[list[str]]` · line 51

id: `lychd.config.settings.LychdSettings.alliances`

- reads by: `tests.unit.domain.sandbox.paths.test_grants.test_share_directory_changes_only_the_explicit_grant`

### class `ViteSettings(BaseModel)` · line 57

id: `lychd.config.settings.ViteSettings`

Frontend development listener and static asset location.

- inherits: `pydantic.BaseModel`
- calls: `pydantic.ConfigDict`, `pydantic.Field`
- reads: `typing.Annotated`, `lychd.config.constants.DEFAULT_SERVER_HOST`, `lychd.config.unique.HOST_PORT`
- reads by: `lychd.config.settings._SettingsValues`
- annotated as by: `lychd.config.settings._SettingsValues.vite`

### field `model_config` · line 60

id: `lychd.config.settings.ViteSettings.model_config`


### field `dev_mode: bool` · line 62

id: `lychd.config.settings.ViteSettings.dev_mode`


### field `use_server_lifespan: bool` · line 63

id: `lychd.config.settings.ViteSettings.use_server_lifespan`


### field `host: str` · line 67

id: `lychd.config.settings.ViteSettings.host`


### field `port: Annotated[int, HOST_PORT]` · line 68

id: `lychd.config.settings.ViteSettings.port`


### field `hot_reload: bool` · line 69

id: `lychd.config.settings.ViteSettings.hot_reload`


### field `asset_url: str` · line 70

id: `lychd.config.settings.ViteSettings.asset_url`

- calls by: `lychd.config.settings.ViteSettings.set_static_files`

### method `set_static_files(self) -> bool` · line 77

id: `lychd.config.settings.ViteSettings.set_static_files`

Check whether to serve assets locally.

- calls: `lychd.config.settings.ViteSettings.asset_url`

### class `_SettingsValues(BaseModel)` · line 86

id: `lychd.config.settings._SettingsValues`

Validate the root TOML tables without consulting the filesystem or environment.

- inherits: `pydantic.BaseModel`
- calls: `pydantic.ConfigDict`, `pydantic.Field`
- reads: `lychd.config.execution.ExecutionSettings`, `lychd.config.server.ServerSettings`, `lychd.config.settings.LychdSettings`, `lychd.config.settings.ViteSettings`
- inherits by: `lychd.config.settings.Settings`
- instantiates by: `lychd.config.settings.Settings.settings_customise_sources`

### field `model_config` · line 89

id: `lychd.config.settings._SettingsValues.model_config`


### field `server: ServerSettings` · line 91

id: `lychd.config.settings._SettingsValues.server`

- annotated as: `lychd.config.server.ServerSettings`
- reads by: `tests.integration.test_app.server_settings`

### field `lychd: LychdSettings` · line 92

id: `lychd.config.settings._SettingsValues.lychd`

- annotated as: `lychd.config.settings.LychdSettings`

### field `execution: ExecutionSettings` · line 93

id: `lychd.config.settings._SettingsValues.execution`

- annotated as: `lychd.config.execution.ExecutionSettings`

### field `vite: ViteSettings` · line 94

id: `lychd.config.settings._SettingsValues.vite`

- annotated as: `lychd.config.settings.ViteSettings`

### method `check_uniqueness(self) -> Self` · line 97

id: `lychd.config.settings._SettingsValues.check_uniqueness`

Check the marked fields across all settings tables.

- decorated by: `pydantic.model_validator`
- calls: `lychd.config.unique.validate_unique_fields`
- reads: `lychd.system.constants.PATH_LYCHD_TOML`

### class `Settings(_SettingsValues, BaseSettings)` · line 110

id: `lychd.config.settings.Settings`

Load defaults, lychd.toml and nested environment overrides such as SERVER__PORT.

- inherits: `pydantic_settings.BaseSettings`, `lychd.config.settings._SettingsValues`
- calls: `pydantic_settings.SettingsConfigDict`
- annotated as by: `lychd.config.settings.get_settings`
- instantiates by: `lychd.config.settings.get_settings`, `tests.integration.test_app.server_settings`
- reads by: `tests.integration.config.conftest.settings_file`

### field `model_config` · line 113

id: `lychd.config.settings.Settings.model_config`


### method `settings_customise_sources(cls, settings_cls: type[BaseSettings], init_settings: PydanticBaseSettingsSource, env_settings: PydanticBaseSettingsSource, dotenv_settings: PydanticBaseSettingsSource, file_secret_settings: PydanticBaseSettingsSource) -> tuple[PydanticBaseSettingsSource, ...]` · line 117

id: `lychd.config.settings.Settings.settings_customise_sources`

Insert the user TOML file into the settings source order.

- decorated by: `typing.override`
- instantiates: `lychd.config.settings._SettingsValues`
- calls: `pydantic_settings.TomlConfigSettingsSource`, `lychd.system.paths.get_config_path`
- parameters: `dotenv_settings` (PydanticBaseSettingsSource), `env_settings` (PydanticBaseSettingsSource), `file_secret_settings` (PydanticBaseSettingsSource), `init_settings` (PydanticBaseSettingsSource), `settings_cls` (type[BaseSettings])
- local variables: `toml_source`

### def `get_settings() -> Settings` · line 156

id: `lychd.config.settings.get_settings`

Load settings for the current process and user.

- instantiates: `lychd.config.settings.Settings`
- annotated as: `lychd.config.settings.Settings`
- calls by: `lychd.app.create_app`, `tests.integration.config.test_settings.test_environment_overrides_one_web_setting`, `tests.integration.config.test_settings.test_manual_edit_cannot_hide_a_reserved_port`, `tests.integration.config.test_settings_save.test_save_preserves_toml_source`, `tests.integration.test_app.test_file_preview_is_private_in_http_logs`

### def `save_settings(toml_text: str) -> None` · line 170

id: `lychd.config.settings.save_settings`

Validate and atomically replace the user's lychd.toml, preserving the supplied text.

- instantiates: `lychd.config.settings.save_settings.CandidateSettings`
- calls: `lychd.config.toml.staged_toml`, `lychd.system.paths.get_config_path`
- calls by: `tests.integration.config.test_settings_save.test_conflicting_save_keeps_existing_file`, `tests.integration.config.test_settings_save.test_save_preserves_toml_source`
- parameters: `toml_text` (str)
- local variables: `staged`

### class `CandidateSettings(Settings)` · line 184

id: `lychd.config.settings.save_settings.CandidateSettings`

Load the proposed file with the same overrides as the running application.

- instantiates by: `lychd.config.settings.save_settings`

### field `model_config` · line 187

id: `lychd.config.settings.save_settings.CandidateSettings.model_config`


## Call graph (internal only, first 60 edges)

```mermaid
flowchart LR
  n0["ViteSettings.set_static_files"] -->|calls| n1["config.settings.ViteSettings.asset_url"]
  n2["_SettingsValues.check_uniqueness"] -->|calls| n3["config.unique.validate_unique_fields"]
  n4["Settings"] -->|inherits| n5["config.settings._SettingsValues"]
  n6["Settings.settings_customise_sources"] -->|instantiates| n5["config.settings._SettingsValues"]
  n6["Settings.settings_customise_sources"] -->|calls| n7["system.paths.get_config_path"]
  n8["get_settings"] -->|instantiates| n4["config.settings.Settings"]
  n9["save_settings"] -->|instantiates| n10["config.settings.save_settings.CandidateSettings"]
  n9["save_settings"] -->|calls| n11["config.toml.staged_toml"]
  n9["save_settings"] -->|calls| n7["system.paths.get_config_path"]
```

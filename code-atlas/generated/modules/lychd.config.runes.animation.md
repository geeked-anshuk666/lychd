# `lychd.config.runes.animation`

File: `src/backend/lychd/config/runes/animation.py` (33 lines) · group: source

> TOML rune settings for local Soulstones and remote Portals.

## Imports

Internal: `lychd.config.runes.base`, `lychd.config.runes.base.RuneConfig`, `lychd.config.unique`, `lychd.config.unique.HOST_PORT`

External packages: `pydantic`, `typing`

Imported lazily (inside a function or `TYPE_CHECKING`): none

Imported by: `lychd.domain.animation.animators`, `tests.unit.config.test_unique`

## Symbols

### class `AnimatorConfig(RuneConfig)` · line 11

id: `lychd.config.runes.animation.AnimatorConfig`

Shared rune fields for naming and addressing an animator.

- inherits: `lychd.config.runes.base.RuneConfig`
- calls: `pydantic.Field`
- reads: `pydantic.AnyHttpUrl`
- inherits by: `lychd.config.runes.animation.PortalConfig`, `lychd.config.runes.animation.SoulstoneConfig`

### field `name: str` · line 14

id: `lychd.config.runes.animation.AnimatorConfig.name`


### field `description: str` · line 15

id: `lychd.config.runes.animation.AnimatorConfig.description`


### field `base_url: AnyHttpUrl | None` · line 16

id: `lychd.config.runes.animation.AnimatorConfig.base_url`


### class `SoulstoneConfig(AnimatorConfig)` · line 19

id: `lychd.config.runes.animation.SoulstoneConfig`

A locally managed runtime and its optional model location.

- inherits: `lychd.config.runes.animation.AnimatorConfig`
- calls: `pydantic.Field`
- reads: `typing.Annotated`, `lychd.config.unique.HOST_PORT`
- instantiates by: `tests.unit.config.test_unique.test_all_conflicting_local_ports_report_every_owner`, `tests.unit.config.test_unique.test_remote_and_unspecified_ports_do_not_reserve_a_listener`, `tests.unit.config.test_unique.test_unmarked_scalar_fields_are_never_read`
- reads by: `tests.unit.config.test_unique.test_unmarked_scalar_fields_are_never_read`

### field `runtime: str` · line 22

id: `lychd.config.runes.animation.SoulstoneConfig.runtime`


### field `model_path: str | None` · line 23

id: `lychd.config.runes.animation.SoulstoneConfig.model_path`


### field `port: Annotated[int | None, HOST_PORT]` · line 24

id: `lychd.config.runes.animation.SoulstoneConfig.port`


### class `PortalConfig(AnimatorConfig)` · line 27

id: `lychd.config.runes.animation.PortalConfig`

A remote provider and the name of its optional credential.

- inherits: `lychd.config.runes.animation.AnimatorConfig`
- calls: `pydantic.Field`
- instantiates by: `tests.unit.config.test_unique.test_remote_and_unspecified_ports_do_not_reserve_a_listener`

### field `provider_name: str` · line 30

id: `lychd.config.runes.animation.PortalConfig.provider_name`


### field `api_key_secret_name: str | None` · line 31

id: `lychd.config.runes.animation.PortalConfig.api_key_secret_name`


## Call graph (internal only, first 60 edges)

```mermaid
flowchart LR
  n0["AnimatorConfig"] -->|inherits| n1["config.runes.base.RuneConfig"]
  n2["SoulstoneConfig"] -->|inherits| n0["config.runes.animation.AnimatorConfig"]
  n3["PortalConfig"] -->|inherits| n0["config.runes.animation.AnimatorConfig"]
```

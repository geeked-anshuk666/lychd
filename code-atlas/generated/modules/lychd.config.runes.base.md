# `lychd.config.runes.base`

File: `src/backend/lychd/config/runes/base.py` (11 lines) · group: source

> Define the shared validation policy for TOML rune schemas.

## Imports

Internal: none

External packages: `abc`, `pydantic`

Imported lazily (inside a function or `TYPE_CHECKING`): none

Imported by: `lychd.config.runes.animation`, `lychd.config.runes.protocol`, `lychd.domain.animation.animators`

## Symbols

### class `RuneConfig(BaseModel, ABC)` · line 8

id: `lychd.config.runes.base.RuneConfig`

Base schema for one TOML rune.

- inherits: `abc.ABC`, `pydantic.BaseModel`
- calls: `pydantic.ConfigDict`
- inherits by: `lychd.config.runes.animation.AnimatorConfig`

### field `model_config` · line 11

id: `lychd.config.runes.base.RuneConfig.model_config`


# `lychd.domain.animation.schemas.model_info`

File: `src/backend/lychd/domain/animation/schemas/model_info.py` (13 lines) · group: source

> Model information advertised by a connector.

## Imports

Internal: none

External packages: `pydantic`

Imported lazily (inside a function or `TYPE_CHECKING`): none

Imported by: `lychd.domain.animation.connectors`

## Symbols

### class `ModelInfo(BaseModel)` · line 6

id: `lychd.domain.animation.schemas.model_info.ModelInfo`

A discoverable model's identifier and optional description.

- inherits: `pydantic.BaseModel`
- calls: `pydantic.ConfigDict`, `pydantic.Field`

### field `model_config` · line 9

id: `lychd.domain.animation.schemas.model_info.ModelInfo.model_config`


### field `id: str` · line 11

id: `lychd.domain.animation.schemas.model_info.ModelInfo.id`


### field `description: str | None` · line 12

id: `lychd.domain.animation.schemas.model_info.ModelInfo.description`


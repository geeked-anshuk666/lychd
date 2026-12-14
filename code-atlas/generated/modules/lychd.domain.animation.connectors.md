# `lychd.domain.animation.connectors`

File: `src/backend/lychd/domain/animation/connectors.py` (70 lines) · group: source

> Endpoint and capability interfaces implemented by animator connectors.

## Imports

Internal: `lychd.domain.animation.schemas.model_info`, `lychd.domain.animation.schemas.model_info.ModelInfo`

External packages: `abc`, `collections`, `pydantic_ai`, `typing`

Imported lazily (inside a function or `TYPE_CHECKING`): `pydantic_ai`, `lychd.domain.animation.schemas.model_info`, `lychd.domain.animation.schemas.model_info.ModelInfo`

Imported by: `lychd.domain.animation.animators`

## Symbols

### class `Connector(ABC)` · line 16

id: `lychd.domain.animation.connectors.Connector`

The endpoint and protocol shared by animator connectors.

- inherits: `abc.ABC`

### method `kind(self) -> str` · line 21

id: `lychd.domain.animation.connectors.Connector.kind`

Identify the connector protocol. TODO this might be substituted with capability or smth.

- decorated by: `abc.abstractmethod`

### method `base_url(self) -> str` · line 30

id: `lychd.domain.animation.connectors.Connector.base_url`

Expose the address for this connector.

- decorated by: `abc.abstractmethod`

### class `ModelConnector(ABC)` · line 38

id: `lychd.domain.animation.connectors.ModelConnector`

Model discovery and selection for an animator endpoint.

- inherits: `abc.ABC`

### method `list_models(self) -> Sequence[ModelInfo]` · line 42

id: `lychd.domain.animation.connectors.ModelConnector.list_models`

Discover the available models.

- decorated by: `abc.abstractmethod`

### method `get_model(self, *, model_id: str | None=None) -> Model` · line 50

id: `lychd.domain.animation.connectors.ModelConnector.get_model`

Resolve a model through this connector.

- decorated by: `abc.abstractmethod`
- parameters: `model_id` (str | None)

### class `ToolConnector(ABC)` · line 61

id: `lychd.domain.animation.connectors.ToolConnector`

Access to the toolsets exposed by an animator endpoint.

- inherits: `abc.ABC`

### method `get_toolsets(self) -> Sequence[AbstractToolset]` · line 65

id: `lychd.domain.animation.connectors.ToolConnector.get_toolsets`

Discover the available tools.

- decorated by: `abc.abstractmethod`

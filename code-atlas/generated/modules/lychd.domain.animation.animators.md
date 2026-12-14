# `lychd.domain.animation.animators`

File: `src/backend/lychd/domain/animation/animators.py` (55 lines) · group: source

> Typed handles for local and remote animator runtimes.

## Imports

Internal: `lychd.config.runes.animation`, `lychd.config.runes.animation.PortalConfig`, `lychd.config.runes.animation.SoulstoneConfig`, `lychd.config.runes.base`, `lychd.config.runes.base.RuneConfig`, `lychd.domain.animation.connectors`, `lychd.domain.animation.connectors.Connector`

External packages: `abc`

Imported lazily (inside a function or `TYPE_CHECKING`): none

Imported by: nobody

## Symbols

### class `Animator(ABC)` · line 10

id: `lychd.domain.animation.animators.Animator`

A runtime handle that pairs a connector with its validated rune.

- inherits: `abc.ABC`

### method `rune(self) -> R` · line 15

id: `lychd.domain.animation.animators.Animator.rune`

Expose the configuration for this runtime.

- decorated by: `abc.abstractmethod`

### method `name(self) -> str` · line 24

id: `lychd.domain.animation.animators.Animator.name`

Expose the runtime name.

- decorated by: `abc.abstractmethod`
- reads by: `lychd.domain.animation.animators.Animator.id`

### method `id(self) -> str` · line 32

id: `lychd.domain.animation.animators.Animator.id`

Provide the default runtime identifier.

- reads: `lychd.domain.animation.animators.Animator.name`

### method `connector(self) -> C` · line 42

id: `lychd.domain.animation.animators.Animator.connector`

Expose access to this runtime.

- decorated by: `abc.abstractmethod`

### class `Soulstone(Animator[C, R])` · line 50

id: `lychd.domain.animation.animators.Soulstone`

An animator whose runtime is managed locally.


### class `Portal(Animator[C, R])` · line 54

id: `lychd.domain.animation.animators.Portal`

An animator backed by a remote service.


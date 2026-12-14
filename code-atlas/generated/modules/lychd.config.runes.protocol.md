# `lychd.config.runes.protocol`

File: `src/backend/lychd/config/runes/protocol.py` (19 lines) · group: source

> The runtime contract for configured runes.

## Imports

Internal: `lychd.config.runes.base`, `lychd.config.runes.base.RuneConfig`

External packages: `typing`

Imported lazily (inside a function or `TYPE_CHECKING`): none

Imported by: nobody

## Symbols

### class `Runic(Protocol)` · line 9

id: `lychd.config.runes.protocol.Runic`

A runtime object that exposes the rune it was built from.

- inherits: `typing.Protocol`
- decorated by: `typing.runtime_checkable`

### method `rune(self) -> T` · line 13

id: `lychd.config.runes.protocol.Runic.rune`

Expose the runtime's configuration.


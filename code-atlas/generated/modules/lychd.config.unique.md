# `lychd.config.unique`

File: `src/backend/lychd/config/unique.py` (118 lines) · group: source

> Check field values reserved by settings and rune declarations in one installation.

## Imports

Internal: none

External packages: `collections`, `dataclasses`, `functools`, `inspect`, `pydantic`, `typing`

Imported lazily (inside a function or `TYPE_CHECKING`): none

Imported by: `lychd.config.runes.animation`, `lychd.config.server`, `lychd.config.settings`, `tests.unit.config.test_unique`

## Symbols

### class `Unique` · line 14

id: `lychd.config.unique.Unique`

Reserve a validated int or str within a group. None leaves the reservation unset.

- decorated by: `dataclasses.dataclass`
- instantiates by: `lychd.config.unique`, `tests.unit.config.test_unique.Declaration`
- reads by: `lychd.config.unique._reservation_fields`

### field `group: str` · line 21

id: `lychd.config.unique.Unique.group`


### variable `HOST_PORT` · line 24

id: `lychd.config.unique.HOST_PORT`

- reads by: `lychd.config.runes.animation.SoulstoneConfig`, `lychd.config.server.ServerSettings`, `lychd.config.settings.ViteSettings`

### def `validate_unique_fields(documents: Mapping[str, BaseModel]) -> None` · line 27

id: `lychd.config.unique.validate_unique_fields`

Check all marked values in one set of validated declarations, including defaults.

- calls: `collections.defaultdict`, `lychd.config.unique._reservations`
- reads: `collections.defaultdict`
- calls by: `lychd.config.settings._SettingsValues.check_uniqueness`, `tests.unit.config.test_unique.test_all_conflicting_local_ports_report_every_owner`, `tests.unit.config.test_unique.test_integer_and_text_identifiers_are_distinct`, `tests.unit.config.test_unique.test_marked_fields_match_by_group_in_nested_tables`, `tests.unit.config.test_unique.test_remote_and_unspecified_ports_do_not_reserve_a_listener`, `tests.unit.config.test_unique.test_unique_fields_are_discovered_once_across_runes`, `tests.unit.config.test_unique.test_unmarked_scalar_fields_are_never_read`, `tests.unit.config.test_unique.test_unsupported_reservation_reports_its_field`
- parameters: `documents` (Mapping[str, BaseModel])
- local variables: `_`, `conflicts`, `document`, `group`, `message`, `owners`, `path`, `paths`, `source`, `value`

### def `_reservation_fields(model: type[BaseModel]) -> dict[str, tuple[str, ...]]` · line 53

id: `lychd.config.unique._reservation_fields`

Find marked fields and fields that can lead to nested models.

- decorated by: `functools.lru_cache`
- calls: `lychd.config.unique._may_contain_model`
- reads: `lychd.config.unique.Unique`
- calls by: `lychd.config.unique._reservations`
- parameters: `model` (type[BaseModel])
- local variables: `field`, `fields`, `groups`, `marker`, `name`

### def `_may_contain_model(annotation: object) -> bool` · line 70

id: `lychd.config.unique._may_contain_model`

Check whether a field's validated value could contain a model.

- calls: `inspect.isabstract`, `typing.get_args`, `typing.get_origin`
- reads: `pydantic.BaseModel`, `typing.Annotated`, `typing.Any`, `typing.Literal`
- calls by: `lychd.config.unique._reservation_fields`
- parameters: `annotation` (object)
- local variables: `arg`, `args`, `origin`

### def `_reservations(value: object, path: str) -> Iterator[tuple[str, object, str]]` · line 92

id: `lychd.config.unique._reservations`

Find reservations in validated models, including TOML tables and arrays of tables.

- calls: `typing.cast`, `lychd.config.unique._reservation_fields`
- reads: `pydantic.BaseModel`
- calls by: `lychd.config.unique.validate_unique_fields`
- parameters: `path` (str), `value` (object)
- local variables: `field_path`, `group`, `groups`, `index`, `item`, `key`, `name`

## Call graph (internal only, first 60 edges)

```mermaid
flowchart LR
  n0["validate_unique_fields"] -->|calls| n1["config.unique._reservations"]
  n2["_reservation_fields"] -->|calls| n3["config.unique._may_contain_model"]
  n1["_reservations"] -->|calls| n2["config.unique._reservation_fields"]
```

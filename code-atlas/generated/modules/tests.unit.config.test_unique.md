# `tests.unit.config.test_unique`

File: `src/backend/tests/unit/config/test_unique.py` (145 lines) · group: test

> Verify reservations shared by settings and independently parsed rune documents.

## Imports

Internal: `lychd.config.db`, `lychd.config.db.DatabaseSettings`, `lychd.config.runes.animation`, `lychd.config.runes.animation.PortalConfig`, `lychd.config.runes.animation.SoulstoneConfig`, `lychd.config.server`, `lychd.config.server.ServerSettings`, `lychd.config.unique`, `lychd.config.unique.Unique`, `lychd.config.unique.validate_unique_fields`

External packages: `collections`, `pydantic`, `pytest`, `re`, `typing`, `unittest`

Imported lazily (inside a function or `TYPE_CHECKING`): none

Imported by: nobody

## Symbols

### class `Declaration(BaseModel)` · line 17

id: `tests.unit.config.test_unique.Declaration`

Keep the original field type so the reservation check sees the supplied value.

- inherits: `pydantic.BaseModel`
- instantiates: `lychd.config.unique.Unique`
- reads: `typing.Annotated`
- instantiates by: `tests.unit.config.test_unique.test_integer_and_text_identifiers_are_distinct`, `tests.unit.config.test_unique.test_unsupported_reservation_reports_its_field`

### field `identifier: Annotated[object, Unique('identifier')]` · line 20

id: `tests.unit.config.test_unique.Declaration.identifier`


### class `FrozenService(BaseModel)` · line 23

id: `tests.unit.config.test_unique.FrozenService`

Provide a hashable object with a nested integer field.

- inherits: `pydantic.BaseModel`

### field `port: int` · line 26

id: `tests.unit.config.test_unique.FrozenService.port`


### def `test_integer_and_text_identifiers_are_distinct() -> None` · line 30

id: `tests.unit.config.test_unique.test_integer_and_text_identifiers_are_distinct`

Reserve integer 1 and text "1" independently in the same group.

- decorated by: `pytest.mark.unit`
- instantiates: `tests.unit.config.test_unique.Declaration`
- calls: `lychd.config.unique.validate_unique_fields`

### def `test_unsupported_reservation_reports_its_field(value: object) -> None` · line 37

id: `tests.unit.config.test_unique.test_unsupported_reservation_reports_its_field`

Reject the marked field even when its value is hashable.

- decorated by: `pytest.mark.parametrize`, `pytest.mark.unit`
- instantiates: `tests.unit.config.test_unique.Declaration`
- calls: `pytest.raises`, `lychd.config.unique.validate_unique_fields`
- parameters: `value` (object)

### def `test_all_conflicting_local_ports_report_every_owner() -> None` · line 48

id: `tests.unit.config.test_unique.test_all_conflicting_local_ports_report_every_owner`

Include the default server port and report every rune sharing either listener.

- decorated by: `pytest.mark.unit`
- instantiates: `lychd.config.runes.animation.SoulstoneConfig`, `lychd.config.server.ServerSettings`
- calls: `pytest.raises`, `re.findall`, `lychd.config.unique.validate_unique_fields`
- reads: `lychd.config.server.ServerSettings.port`
- local variables: `error`, `line`, `name`, `owners`, `port`, `ports`, `runes`, `server`

### def `test_unique_fields_are_discovered_once_across_runes() -> None` · line 63

id: `tests.unit.config.test_unique.test_unique_fields_are_discovered_once_across_runes`

Read the port declaration once and compare the current value of every rune.

- decorated by: `pytest.mark.unit`
- instantiates: `tests.unit.config.test_unique.test_unique_fields_are_discovered_once_across_runes.FieldMetadata`, `tests.unit.config.test_unique.test_unique_fields_are_discovered_once_across_runes.Rune`
- calls: `pytest.raises`, `lychd.config.unique.validate_unique_fields`
- reads: `tests.unit.config.test_unique.test_unique_fields_are_discovered_once_across_runes.Rune`
- local variables: `error`, `field`, `gamma`, `metadata`, `runes`

### class `Rune(BaseModel)` · line 66

id: `tests.unit.config.test_unique.test_unique_fields_are_discovered_once_across_runes.Rune`

- instantiates by: `tests.unit.config.test_unique.test_unique_fields_are_discovered_once_across_runes`
- reads by: `tests.unit.config.test_unique.test_unique_fields_are_discovered_once_across_runes`

### field `port: Annotated[int, Unique('host-tcp-port')]` · line 67

id: `tests.unit.config.test_unique.test_unique_fields_are_discovered_once_across_runes.Rune.port`


### class `FieldMetadata(list[object])` · line 69

id: `tests.unit.config.test_unique.test_unique_fields_are_discovered_once_across_runes.FieldMetadata`

- instantiates by: `tests.unit.config.test_unique.test_unique_fields_are_discovered_once_across_runes`

### field `scans` · line 70

id: `tests.unit.config.test_unique.test_unique_fields_are_discovered_once_across_runes.FieldMetadata.scans`

- writes by: `tests.unit.config.test_unique.test_unique_fields_are_discovered_once_across_runes.FieldMetadata.__iter__`

### method `__iter__(self) -> Iterator[object]` · line 73

id: `tests.unit.config.test_unique.test_unique_fields_are_discovered_once_across_runes.FieldMetadata.__iter__`

Count each scan of the field's metadata.

- decorated by: `typing.override`
- writes: `tests.unit.config.test_unique.test_unique_fields_are_discovered_once_across_runes.FieldMetadata.scans`

### def `test_unmarked_scalar_fields_are_never_read() -> None` · line 99

id: `tests.unit.config.test_unique.test_unmarked_scalar_fields_are_never_read`

Collect ports from both instances without reading either rune's description.

- decorated by: `pytest.mark.unit`
- instantiates: `lychd.config.runes.animation.SoulstoneConfig`
- calls: `unittest.mock.patch.object`, `lychd.config.unique.validate_unique_fields`
- reads: `unittest.mock.PropertyMock`, `lychd.config.runes.animation.SoulstoneConfig`
- local variables: `description`, `name`, `port`, `runes`

### def `test_remote_and_unspecified_ports_do_not_reserve_a_listener() -> None` · line 108

id: `tests.unit.config.test_unique.test_remote_and_unspecified_ports_do_not_reserve_a_listener`

Allow a database connection and a remote provider to target an existing port.

- decorated by: `pytest.mark.unit`
- instantiates: `lychd.config.db.DatabaseSettings`, `lychd.config.runes.animation.PortalConfig`, `lychd.config.runes.animation.SoulstoneConfig`, `lychd.config.server.ServerSettings`
- calls: `lychd.config.unique.validate_unique_fields`
- local variables: `port`, `server`

### def `test_marked_fields_match_by_group_in_nested_tables() -> None` · line 125

id: `tests.unit.config.test_unique.test_marked_fields_match_by_group_in_nested_tables`

Compare differently named fields across documents while allowing equal values in different groups.

- decorated by: `pytest.mark.unit`
- instantiates: `tests.unit.config.test_unique.test_marked_fields_match_by_group_in_nested_tables.Extension`, `tests.unit.config.test_unique.test_marked_fields_match_by_group_in_nested_tables.Service`, `tests.unit.config.test_unique.test_marked_fields_match_by_group_in_nested_tables.Worker`
- calls: `pytest.raises`, `lychd.config.unique.validate_unique_fields`
- local variables: `error`, `extension`, `value`

### class `Service(BaseModel)` · line 128

id: `tests.unit.config.test_unique.test_marked_fields_match_by_group_in_nested_tables.Service`

- instantiates by: `tests.unit.config.test_unique.test_marked_fields_match_by_group_in_nested_tables`

### field `display_name: Annotated[str, Unique('service-name')]` · line 129

id: `tests.unit.config.test_unique.test_marked_fields_match_by_group_in_nested_tables.Service.display_name`


### field `account_name: Annotated[str, Unique('account-name')]` · line 130

id: `tests.unit.config.test_unique.test_marked_fields_match_by_group_in_nested_tables.Service.account_name`


### class `Extension(BaseModel)` · line 132

id: `tests.unit.config.test_unique.test_marked_fields_match_by_group_in_nested_tables.Extension`

- instantiates by: `tests.unit.config.test_unique.test_marked_fields_match_by_group_in_nested_tables`

### field `services: dict[str, list[Service]]` · line 133

id: `tests.unit.config.test_unique.test_marked_fields_match_by_group_in_nested_tables.Extension.services`


### class `Worker(BaseModel)` · line 135

id: `tests.unit.config.test_unique.test_marked_fields_match_by_group_in_nested_tables.Worker`

- instantiates by: `tests.unit.config.test_unique.test_marked_fields_match_by_group_in_nested_tables`

### field `name: Annotated[str, Unique('service-name')]` · line 136

id: `tests.unit.config.test_unique.test_marked_fields_match_by_group_in_nested_tables.Worker.name`


## Call graph (internal only, first 60 edges)

```mermaid
flowchart LR
  n0["Declaration"] -->|instantiates| n1["config.unique.Unique"]
  n2["test_integer_and_text_identifiers_are_distinct"] -->|calls| n3["config.unique.validate_unique_fields"]
  n2["test_integer_and_text_identifiers_are_distinct"] -->|instantiates| n0["tests.unit.config.test_unique.Declaration"]
  n4["test_unsupported_reservation_reports_its_field"] -->|calls| n3["config.unique.validate_unique_fields"]
  n4["test_unsupported_reservation_reports_its_field"] -->|instantiates| n0["tests.unit.config.test_unique.Declaration"]
  n5["test_all_conflicting_local_ports_report_every_owner"] -->|instantiates| n6["config.runes.animation.SoulstoneConfig"]
  n5["test_all_conflicting_local_ports_report_every_owner"] -->|instantiates| n7["config.server.ServerSettings"]
  n5["test_all_conflicting_local_ports_report_every_owner"] -->|calls| n3["config.unique.validate_unique_fields"]
  n8["test_unique_fields_are_discovered_once_across_runes"] -->|calls| n3["config.unique.validate_unique_fields"]
  n8["test_unique_fields_are_discovered_once_across_runes"] -->|instantiates| n9["tests.unit.config.test_unique.test_unique_fields_are_discovered_once_across_runes.FieldMetadata"]
  n8["test_unique_fields_are_discovered_once_across_runes"] -->|instantiates| n10["tests.unit.config.test_unique.test_unique_fields_are_discovered_once_across_runes.Rune"]
  n11["test_unique_fields_are_discovered_once_across_runes.FieldMetadata.__iter__"] -->|writes| n12["tests.unit.config.test_unique.test_unique_fields_are_discovered_once_across_runes.FieldMetadata.scans"]
  n13["test_unmarked_scalar_fields_are_never_read"] -->|instantiates| n6["config.runes.animation.SoulstoneConfig"]
  n13["test_unmarked_scalar_fields_are_never_read"] -->|calls| n3["config.unique.validate_unique_fields"]
  n14["test_remote_and_unspecified_ports_do_not_reserve_a_listener"] -->|instantiates| n15["config.db.DatabaseSettings"]
  n14["test_remote_and_unspecified_ports_do_not_reserve_a_listener"] -->|instantiates| n16["config.runes.animation.PortalConfig"]
  n14["test_remote_and_unspecified_ports_do_not_reserve_a_listener"] -->|instantiates| n6["config.runes.animation.SoulstoneConfig"]
  n14["test_remote_and_unspecified_ports_do_not_reserve_a_listener"] -->|instantiates| n7["config.server.ServerSettings"]
  n14["test_remote_and_unspecified_ports_do_not_reserve_a_listener"] -->|calls| n3["config.unique.validate_unique_fields"]
  n17["test_marked_fields_match_by_group_in_nested_tables"] -->|calls| n3["config.unique.validate_unique_fields"]
  n17["test_marked_fields_match_by_group_in_nested_tables"] -->|instantiates| n18["tests.unit.config.test_unique.test_marked_fields_match_by_group_in_nested_tables.Extension"]
  n17["test_marked_fields_match_by_group_in_nested_tables"] -->|instantiates| n19["tests.unit.config.test_unique.test_marked_fields_match_by_group_in_nested_tables.Service"]
  n17["test_marked_fields_match_by_group_in_nested_tables"] -->|instantiates| n20["tests.unit.config.test_unique.test_marked_fields_match_by_group_in_nested_tables.Worker"]
```

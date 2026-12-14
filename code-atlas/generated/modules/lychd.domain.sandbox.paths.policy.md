# `lychd.domain.sandbox.paths.policy`

File: `src/backend/lychd/domain/sandbox/paths/policy.py` (73 lines) · group: source

> Define the approved paths and freeze their locations for one profile revision.

## Imports

Internal: none

External packages: `dataclasses`, `pathlib`, `typing`

Imported lazily (inside a function or `TYPE_CHECKING`): none

Imported by: `lychd.domain.sandbox.paths.files`, `lychd.domain.sandbox.paths.grants`, `lychd.domain.sandbox.paths.guard`, `lychd.domain.sandbox.service`, `tests.integration.domain.sandbox.paths.test_sandbox_files`, `tests.unit.domain.sandbox.paths.test_grants`, `tests.unit.domain.sandbox.paths.test_guard`, `tests.unit.domain.sandbox.test_execution`

## Symbols

### def `_approved_path(path: Path) -> Path` · line 10

id: `lychd.domain.sandbox.paths.policy._approved_path`

Resolve an operator-approved path without depending on the process working directory.

- calls by: `lychd.domain.sandbox.paths.policy.AccessPolicy.__post_init__`, `lychd.domain.sandbox.paths.policy.AccessRoot.__post_init__`
- parameters: `path` (Path)
- local variables: `expanded`, `msg`

### class `AccessRoot` · line 30

id: `lychd.domain.sandbox.paths.policy.AccessRoot`

One approved path and its access. Only an existing directory grants descendants.

- decorated by: `dataclasses.dataclass`
- calls: `dataclasses.field`
- reads: `pathlib.Path`
- reads by: `lychd.domain.sandbox.paths.policy.AccessPolicy`
- instantiates by: `tests.integration.domain.sandbox.paths.test_sandbox_files.test_read_write_and_replace`, `tests.integration.domain.sandbox.paths.test_sandbox_files.test_write_requires_an_existing_writable_parent`, `tests.unit.domain.sandbox.paths.test_guard.test_conflicting_roots_allow_reads_only`, `tests.unit.domain.sandbox.paths.test_guard.test_missing_root_approves_only_one_path`, `tests.unit.domain.sandbox.paths.test_guard.test_nested_roots_and_explicit_denials`, `tests.unit.domain.sandbox.paths.test_guard.test_spelling_variants_preserve_restrictions`, `tests.unit.domain.sandbox.test_execution.test_approved_native_command_receives_literal_arguments`

### field `path: Path` · line 33

id: `lychd.domain.sandbox.paths.policy.AccessRoot.path`

- reads by: `lychd.domain.sandbox.paths.policy.AccessRoot.__post_init__`

### field `access: AccessMode` · line 34

id: `lychd.domain.sandbox.paths.policy.AccessRoot.access`

- reads by: `lychd.domain.sandbox.paths.policy.AccessRoot.__post_init__`

### field `is_directory: bool` · line 35

id: `lychd.domain.sandbox.paths.policy.AccessRoot.is_directory`


### method `__post_init__(self) -> None` · line 37

id: `lychd.domain.sandbox.paths.policy.AccessRoot.__post_init__`

Validate the access mode and snapshot the location of the approved root.

- calls: `lychd.domain.sandbox.paths.policy._approved_path`
- reads: `lychd.domain.sandbox.paths.policy.AccessRoot.access`, `lychd.domain.sandbox.paths.policy.AccessRoot.path`
- local variables: `canonical`, `msg`

### class `AccessPolicy` · line 52

id: `lychd.domain.sandbox.paths.policy.AccessPolicy`

Approved roots, explicit denials, and a working directory for one profile.

- decorated by: `dataclasses.dataclass`
- reads: `pathlib.Path`, `lychd.domain.sandbox.paths.policy.AccessRoot`
- annotated as by: `lychd.domain.sandbox.paths.files.read_file::policy`, `lychd.domain.sandbox.paths.files.write_file::policy`, `lychd.domain.sandbox.paths.grants.share_path::policy`, `lychd.domain.sandbox.paths.guard.check_access::policy`, `lychd.domain.sandbox.service.run_command::policy`
- instantiates by: `tests.integration.domain.sandbox.paths.test_sandbox_files.test_read_write_and_replace`, `tests.integration.domain.sandbox.paths.test_sandbox_files.test_write_requires_an_existing_writable_parent`, `tests.unit.domain.sandbox.paths.test_grants.test_share_directory_changes_only_the_explicit_grant`, `tests.unit.domain.sandbox.paths.test_grants.test_share_rejects_non_directories_and_broad_grants`, `tests.unit.domain.sandbox.paths.test_grants.test_share_respects_write_protection`, `tests.unit.domain.sandbox.paths.test_guard.test_conflicting_roots_allow_reads_only`, `tests.unit.domain.sandbox.paths.test_guard.test_default_deny`, `tests.unit.domain.sandbox.paths.test_guard.test_missing_root_approves_only_one_path`, `tests.unit.domain.sandbox.paths.test_guard.test_nested_roots_and_explicit_denials`, `tests.unit.domain.sandbox.paths.test_guard.test_spelling_variants_preserve_restrictions`, `tests.unit.domain.sandbox.test_execution.test_approved_native_command_receives_literal_arguments`, `tests.unit.domain.sandbox.test_execution.test_restricted_command_never_launches`

### field `roots: tuple[AccessRoot, ...]` · line 58

id: `lychd.domain.sandbox.paths.policy.AccessPolicy.roots`

- reads by: `lychd.domain.sandbox.paths.guard.check_access`, `lychd.domain.sandbox.paths.policy.AccessPolicy.__post_init__`

### field `workspace: Path | None` · line 59

id: `lychd.domain.sandbox.paths.policy.AccessPolicy.workspace`

- reads by: `lychd.domain.sandbox.paths.guard.check_access`, `lychd.domain.sandbox.paths.policy.AccessPolicy.__post_init__`

### field `protected: tuple[Path, ...]` · line 60

id: `lychd.domain.sandbox.paths.policy.AccessPolicy.protected`

- reads by: `lychd.domain.sandbox.paths.grants.share_path`, `lychd.domain.sandbox.paths.guard.check_access`, `lychd.domain.sandbox.paths.policy.AccessPolicy.__post_init__`

### field `write_protected: tuple[Path, ...]` · line 61

id: `lychd.domain.sandbox.paths.policy.AccessPolicy.write_protected`

- reads by: `lychd.domain.sandbox.paths.grants.share_path`, `lychd.domain.sandbox.paths.guard.check_access`, `lychd.domain.sandbox.paths.policy.AccessPolicy.__post_init__`

### method `__post_init__(self) -> None` · line 63

id: `lychd.domain.sandbox.paths.policy.AccessPolicy.__post_init__`

Snapshot the workspace and protected paths at profile activation.

- calls: `lychd.domain.sandbox.paths.policy._approved_path`
- reads: `lychd.domain.sandbox.paths.policy.AccessPolicy.protected`, `lychd.domain.sandbox.paths.policy.AccessPolicy.roots`, `lychd.domain.sandbox.paths.policy.AccessPolicy.workspace`, `lychd.domain.sandbox.paths.policy.AccessPolicy.write_protected`
- local variables: `path`

## Call graph (internal only, first 60 edges)

```mermaid
flowchart LR
  n0["AccessRoot.__post_init__"] -->|calls| n1["domain.sandbox.paths.policy._approved_path"]
  n2["AccessPolicy.__post_init__"] -->|calls| n1["domain.sandbox.paths.policy._approved_path"]
```

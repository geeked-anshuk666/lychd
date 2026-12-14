# `lychd.domain.sandbox.paths.guard`

File: `src/backend/lychd/domain/sandbox/paths/guard.py` (122 lines) · group: source

> Resolve a requested path and enforce the approved profile's sharing rules.

## Imports

Internal: `lychd.domain.sandbox.paths.policy`, `lychd.domain.sandbox.paths.policy.AccessPolicy`

External packages: `pathlib`, `sys`, `typing`, `unicodedata`

Imported lazily (inside a function or `TYPE_CHECKING`): none

Imported by: `lychd.domain.sandbox.paths.files`, `lychd.domain.sandbox.paths.grants`, `lychd.domain.sandbox.service`, `tests.integration.domain.sandbox.paths.test_sandbox_files`, `tests.unit.domain.sandbox.paths.test_grants`, `tests.unit.domain.sandbox.paths.test_guard`

## Symbols

### variable `_PLATFORM_MAY_ALIAS_NAMES: Final` · line 10

id: `lychd.domain.sandbox.paths.guard._PLATFORM_MAY_ALIAS_NAMES`

- reads by: `lychd.domain.sandbox.paths.guard.matches_path`

### class `AccessDeniedError(PermissionError)` · line 13

id: `lychd.domain.sandbox.paths.guard.AccessDeniedError`

The active profile does not authorize an operation on the requested path.

- instantiates by: `lychd.domain.sandbox.paths.grants.share_path`, `lychd.domain.sandbox.paths.guard.check_access`, `lychd.domain.sandbox.paths.guard.resolve_path`
- reads by: `tests.integration.domain.sandbox.paths.test_sandbox_files.test_write_requires_an_existing_writable_parent`, `tests.unit.domain.sandbox.paths.test_grants.test_share_rejects_non_directories_and_broad_grants`, `tests.unit.domain.sandbox.paths.test_grants.test_share_respects_write_protection`, `tests.unit.domain.sandbox.paths.test_guard.test_conflicting_roots_allow_reads_only`, `tests.unit.domain.sandbox.paths.test_guard.test_default_deny`, `tests.unit.domain.sandbox.paths.test_guard.test_missing_root_approves_only_one_path`, `tests.unit.domain.sandbox.paths.test_guard.test_nested_roots_and_explicit_denials`, `tests.unit.domain.sandbox.paths.test_guard.test_spelling_variants_preserve_restrictions`

### def `resolve_path(path: Path | str, cwd: Path | None=None, *, expand_user: bool=True) -> Path` · line 17

id: `lychd.domain.sandbox.paths.guard.resolve_path`

Resolve a path against the supplied workspace or working directory.

- instantiates: `lychd.domain.sandbox.paths.guard.AccessDeniedError`
- calls: `pathlib.Path`
- calls by: `lychd.domain.sandbox.paths.grants._same_root`, `lychd.domain.sandbox.paths.grants.share_path`, `lychd.domain.sandbox.paths.grants.unshare_path`, `lychd.domain.sandbox.paths.guard.check_access`, `tests.unit.domain.sandbox.paths.test_guard.test_literal_home_argument`
- parameters: `cwd` (Path | None), `expand_user` (bool), `path` (Path | str)
- local variables: `candidate`, `msg`

### def `_caseless(part: str) -> str` · line 42

id: `lychd.domain.sandbox.paths.guard._caseless`

Normalize a path component for conservative denial matching.

- calls: `unicodedata.normalize`
- reads by: `lychd.domain.sandbox.paths.guard.matches_path`
- parameters: `part` (str)

### def `matches_path(root: Path, path: Path, *, descendants: bool=True, conservative: bool=False) -> bool` · line 54

id: `lychd.domain.sandbox.paths.guard.matches_path`

Compare canonical path components using the selected scope and spelling rules.

- reads: `lychd.domain.sandbox.paths.guard._PLATFORM_MAY_ALIAS_NAMES`, `lychd.domain.sandbox.paths.guard._caseless`
- calls by: `lychd.domain.sandbox.paths.grants._same_root`, `lychd.domain.sandbox.paths.grants.share_path`, `lychd.domain.sandbox.paths.guard.check_access`
- parameters: `conservative` (bool), `descendants` (bool), `path` (Path), `root` (Path)
- local variables: `requested`

### def `check_access(policy: AccessPolicy, path: Path | str, needed: AccessMode='ro', *, cwd: Path | None=None, expand_user: bool=True) -> Path` · line 72

id: `lychd.domain.sandbox.paths.guard.check_access`

Check the requested access against the active profile and return the resolved path.

- instantiates: `lychd.domain.sandbox.paths.guard.AccessDeniedError`
- calls: `lychd.domain.sandbox.paths.guard.matches_path`, `lychd.domain.sandbox.paths.guard.resolve_path`
- reads: `lychd.domain.sandbox.paths.policy.AccessPolicy.protected`, `lychd.domain.sandbox.paths.policy.AccessPolicy.roots`, `lychd.domain.sandbox.paths.policy.AccessPolicy.workspace`, `lychd.domain.sandbox.paths.policy.AccessPolicy.write_protected`
- calls by: `lychd.domain.sandbox.paths.files.read_file`, `lychd.domain.sandbox.paths.files.write_file`, `lychd.domain.sandbox.service.run_command`, `tests.unit.domain.sandbox.paths.test_guard.test_conflicting_roots_allow_reads_only`, `tests.unit.domain.sandbox.paths.test_guard.test_default_deny`, `tests.unit.domain.sandbox.paths.test_guard.test_missing_root_approves_only_one_path`, `tests.unit.domain.sandbox.paths.test_guard.test_nested_roots_and_explicit_denials`, `tests.unit.domain.sandbox.paths.test_guard.test_spelling_variants_preserve_restrictions`
- parameters: `cwd` (Path | None), `expand_user` (bool), `needed` (AccessMode), `path` (Path | str), `policy` (AccessPolicy)
- local variables: `depth`, `matches`, `msg`, `root`, `target`

## Call graph (internal only, first 60 edges)

```mermaid
flowchart LR
  n0["resolve_path"] -->|instantiates| n1["domain.sandbox.paths.guard.AccessDeniedError"]
  n2["check_access"] -->|instantiates| n1["domain.sandbox.paths.guard.AccessDeniedError"]
  n2["check_access"] -->|calls| n3["domain.sandbox.paths.guard.matches_path"]
  n2["check_access"] -->|calls| n0["domain.sandbox.paths.guard.resolve_path"]
```

# `lychd.domain.sandbox.paths.grants`

File: `src/backend/lychd/domain/sandbox/paths/grants.py` (106 lines) · group: source

> Prepare candidate source lists with `share_path` and `unshare_path`.

## Imports

Internal: `lychd.config.settings`, `lychd.config.settings.LychdSettings`, `lychd.domain.sandbox.paths.guard`, `lychd.domain.sandbox.paths.guard.AccessDeniedError`, `lychd.domain.sandbox.paths.guard.matches_path`, `lychd.domain.sandbox.paths.guard.resolve_path`, `lychd.domain.sandbox.paths.policy`, `lychd.domain.sandbox.paths.policy.AccessPolicy`

External packages: `pathlib`, `typing`

Imported lazily (inside a function or `TYPE_CHECKING`): `pathlib`, `lychd.config.settings`, `lychd.config.settings.LychdSettings`, `lychd.domain.sandbox.paths.policy`, `lychd.domain.sandbox.paths.policy.AccessPolicy`

Imported by: `tests.unit.domain.sandbox.paths.test_grants`

## Symbols

### def `share_path(settings: LychdSettings, raw: Path | str, mode: AccessMode, *, policy: AccessPolicy) -> LychdSettings` · line 16

id: `lychd.domain.sandbox.paths.grants.share_path`

Prepare an explicit directory grant or mode change for later activation.

- instantiates: `lychd.domain.sandbox.paths.guard.AccessDeniedError`
- calls: `lychd.domain.sandbox.paths.grants._candidate`, `lychd.domain.sandbox.paths.guard.matches_path`, `lychd.domain.sandbox.paths.guard.resolve_path`
- reads: `lychd.domain.sandbox.paths.policy.AccessPolicy.protected`, `lychd.domain.sandbox.paths.policy.AccessPolicy.write_protected`
- annotated as: `lychd.config.settings.LychdSettings`
- calls by: `tests.unit.domain.sandbox.paths.test_grants.test_share_directory_changes_only_the_explicit_grant`, `tests.unit.domain.sandbox.paths.test_grants.test_share_rejects_non_directories_and_broad_grants`, `tests.unit.domain.sandbox.paths.test_grants.test_share_respects_write_protection`
- parameters: `mode` (AccessMode), `policy` (AccessPolicy), `raw` (Path | str), `settings` (LychdSettings)
- local variables: `denied`, `msg`, `path`, `root`

### def `unshare_path(settings: LychdSettings, raw: Path | str) -> LychdSettings` · line 55

id: `lychd.domain.sandbox.paths.grants.unshare_path`

Remove an explicit grant, allowing entries for missing directories to be removed.

- calls: `lychd.domain.sandbox.paths.grants._candidate`, `lychd.domain.sandbox.paths.guard.resolve_path`
- annotated as: `lychd.config.settings.LychdSettings`
- calls by: `tests.unit.domain.sandbox.paths.test_grants.test_unshare_leaves_parent_child_and_unrelated_rules`
- parameters: `raw` (Path | str), `settings` (LychdSettings)

### def `_candidate(settings: LychdSettings, path: Path, mode: AccessMode | None) -> LychdSettings` · line 73

id: `lychd.domain.sandbox.paths.grants._candidate`

Copy the settings with the specified canonical source replaced or removed.

- calls: `lychd.domain.sandbox.paths.grants._same_root`
- reads: `lychd.config.settings.LychdSettings.library_sources`, `lychd.config.settings.LychdSettings.work_sources`
- annotated as: `lychd.config.settings.LychdSettings`
- calls by: `lychd.domain.sandbox.paths.grants.share_path`, `lychd.domain.sandbox.paths.grants.unshare_path`
- parameters: `mode` (AccessMode | None), `path` (Path), `settings` (LychdSettings)
- local variables: `library`, `root`, `work`

### def `_same_root(root: Path, path: Path) -> bool` · line 93

id: `lychd.domain.sandbox.paths.grants._same_root`

Identify an exact explicit grant while preserving unrelated legacy entries.

- calls: `lychd.domain.sandbox.paths.guard.matches_path`, `lychd.domain.sandbox.paths.guard.resolve_path`
- calls by: `lychd.domain.sandbox.paths.grants._candidate`
- parameters: `path` (Path), `root` (Path)

## Call graph (internal only, first 60 edges)

```mermaid
flowchart LR
  n0["share_path"] -->|calls| n1["domain.sandbox.paths.grants._candidate"]
  n0["share_path"] -->|instantiates| n2["domain.sandbox.paths.guard.AccessDeniedError"]
  n0["share_path"] -->|calls| n3["domain.sandbox.paths.guard.matches_path"]
  n0["share_path"] -->|calls| n4["domain.sandbox.paths.guard.resolve_path"]
  n5["unshare_path"] -->|calls| n1["domain.sandbox.paths.grants._candidate"]
  n5["unshare_path"] -->|calls| n4["domain.sandbox.paths.guard.resolve_path"]
  n1["_candidate"] -->|calls| n6["domain.sandbox.paths.grants._same_root"]
  n6["_same_root"] -->|calls| n3["domain.sandbox.paths.guard.matches_path"]
  n6["_same_root"] -->|calls| n4["domain.sandbox.paths.guard.resolve_path"]
```

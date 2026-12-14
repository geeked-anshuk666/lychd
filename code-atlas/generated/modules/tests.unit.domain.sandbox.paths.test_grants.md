# `tests.unit.domain.sandbox.paths.test_grants`

File: `src/backend/tests/unit/domain/sandbox/paths/test_grants.py` (98 lines) · group: test

> Verify that grant edits produce isolated settings candidates.

## Imports

Internal: `lychd.config.settings`, `lychd.config.settings.LychdSettings`, `lychd.domain.sandbox.paths.grants`, `lychd.domain.sandbox.paths.grants.share_path`, `lychd.domain.sandbox.paths.grants.unshare_path`, `lychd.domain.sandbox.paths.guard`, `lychd.domain.sandbox.paths.guard.AccessDeniedError`, `lychd.domain.sandbox.paths.policy`, `lychd.domain.sandbox.paths.policy.AccessPolicy`

External packages: `pathlib`, `pytest`

Imported lazily (inside a function or `TYPE_CHECKING`): none

Imported by: nobody

## Symbols

### def `test_share_directory_changes_only_the_explicit_grant(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None` · line 14

id: `tests.unit.domain.sandbox.paths.test_grants.test_share_directory_changes_only_the_explicit_grant`

Move an approved directory to a new access mode in a separate candidate.

- decorated by: `pytest.mark.unit`
- instantiates: `lychd.config.settings.LychdSettings`, `lychd.domain.sandbox.paths.policy.AccessPolicy`
- calls: `lychd.domain.sandbox.paths.grants.share_path`
- reads: `lychd.config.settings.LychdSettings.alliances`, `lychd.config.settings.LychdSettings.library_sources`, `lychd.config.settings.LychdSettings.work_sources`
- parameters: `monkeypatch` (pytest.MonkeyPatch), `tmp_path` (Path)
- local variables: `candidate`, `original`, `policy`, `source`, `unrelated`

### def `test_share_rejects_non_directories_and_broad_grants(tmp_path: Path) -> None` · line 40

id: `tests.unit.domain.sandbox.paths.test_grants.test_share_rejects_non_directories_and_broad_grants`

Validate existence and refuse grants that cover protected directories.

- decorated by: `pytest.mark.unit`
- instantiates: `lychd.config.settings.LychdSettings`, `lychd.domain.sandbox.paths.policy.AccessPolicy`
- calls: `pytest.raises`, `lychd.domain.sandbox.paths.grants.share_path`
- reads: `lychd.domain.sandbox.paths.guard.AccessDeniedError`
- parameters: `tmp_path` (Path)
- local variables: `child`, `file`, `path`, `policy`, `protected`, `settings`

### def `test_share_respects_write_protection(tmp_path: Path) -> None` · line 68

id: `tests.unit.domain.sandbox.paths.test_grants.test_share_respects_write_protection`

Permit a read grant over write-protected content and reject a write grant.

- decorated by: `pytest.mark.unit`
- instantiates: `lychd.config.settings.LychdSettings`, `lychd.domain.sandbox.paths.policy.AccessPolicy`
- calls: `pytest.raises`, `lychd.domain.sandbox.paths.grants.share_path`
- reads: `lychd.domain.sandbox.paths.guard.AccessDeniedError`
- parameters: `tmp_path` (Path)
- local variables: `policy`, `settings`

### def `test_unshare_leaves_parent_child_and_unrelated_rules(tmp_path: Path) -> None` · line 83

id: `tests.unit.domain.sandbox.paths.test_grants.test_unshare_leaves_parent_child_and_unrelated_rules`

Remove a missing explicit root while preserving independent parent and child grants.

- decorated by: `pytest.mark.unit`
- instantiates: `lychd.config.settings.LychdSettings`
- calls: `lychd.domain.sandbox.paths.grants.unshare_path`
- reads: `lychd.config.settings.LychdSettings.library_sources`
- parameters: `tmp_path` (Path)
- local variables: `candidate`, `child`, `original`, `source`

## Call graph (internal only, first 60 edges)

```mermaid
flowchart LR
  n0["test_share_directory_changes_only_the_explicit_grant"] -->|instantiates| n1["config.settings.LychdSettings"]
  n0["test_share_directory_changes_only_the_explicit_grant"] -->|calls| n2["domain.sandbox.paths.grants.share_path"]
  n0["test_share_directory_changes_only_the_explicit_grant"] -->|instantiates| n3["domain.sandbox.paths.policy.AccessPolicy"]
  n4["test_share_rejects_non_directories_and_broad_grants"] -->|instantiates| n1["config.settings.LychdSettings"]
  n4["test_share_rejects_non_directories_and_broad_grants"] -->|calls| n2["domain.sandbox.paths.grants.share_path"]
  n4["test_share_rejects_non_directories_and_broad_grants"] -->|instantiates| n3["domain.sandbox.paths.policy.AccessPolicy"]
  n5["test_share_respects_write_protection"] -->|instantiates| n1["config.settings.LychdSettings"]
  n5["test_share_respects_write_protection"] -->|calls| n2["domain.sandbox.paths.grants.share_path"]
  n5["test_share_respects_write_protection"] -->|instantiates| n3["domain.sandbox.paths.policy.AccessPolicy"]
  n6["test_unshare_leaves_parent_child_and_unrelated_rules"] -->|instantiates| n1["config.settings.LychdSettings"]
  n6["test_unshare_leaves_parent_child_and_unrelated_rules"] -->|calls| n7["domain.sandbox.paths.grants.unshare_path"]
```

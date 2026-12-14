# `tests.unit.domain.sandbox.paths.test_guard`

File: `src/backend/tests/unit/domain/sandbox/paths/test_guard.py` (118 lines) · group: test

> Verify the active path profile grants only explicit access.

## Imports

Internal: `lychd.domain.sandbox.paths.guard`, `lychd.domain.sandbox.paths.guard.AccessDeniedError`, `lychd.domain.sandbox.paths.guard.check_access`, `lychd.domain.sandbox.paths.guard.resolve_path`, `lychd.domain.sandbox.paths.policy`, `lychd.domain.sandbox.paths.policy.AccessPolicy`, `lychd.domain.sandbox.paths.policy.AccessRoot`

External packages: `pathlib`, `pytest`

Imported lazily (inside a function or `TYPE_CHECKING`): none

Imported by: nobody

## Symbols

### def `test_default_deny(tmp_path: Path) -> None` · line 12

id: `tests.unit.domain.sandbox.paths.test_guard.test_default_deny`

Reject requests without an approved root even when the profile has a workspace.

- decorated by: `pytest.mark.unit`
- instantiates: `lychd.domain.sandbox.paths.policy.AccessPolicy`
- calls: `pytest.raises`, `lychd.domain.sandbox.paths.guard.check_access`
- reads: `lychd.domain.sandbox.paths.guard.AccessDeniedError`
- parameters: `tmp_path` (Path)
- local variables: `policy`

### def `test_nested_roots_and_explicit_denials(tmp_path: Path) -> None` · line 26

id: `tests.unit.domain.sandbox.paths.test_guard.test_nested_roots_and_explicit_denials`

Apply the innermost matching root and let protected paths override all grants.

- decorated by: `pytest.mark.unit`
- instantiates: `lychd.domain.sandbox.paths.policy.AccessPolicy`, `lychd.domain.sandbox.paths.policy.AccessRoot`
- calls: `pytest.raises`, `lychd.domain.sandbox.paths.guard.check_access`
- reads: `lychd.domain.sandbox.paths.guard.AccessDeniedError`
- parameters: `tmp_path` (Path)
- local variables: `closed`, `policy`, `reference`, `settings`

### def `test_conflicting_roots_allow_reads_only(tmp_path: Path) -> None` · line 56

id: `tests.unit.domain.sandbox.paths.test_guard.test_conflicting_roots_allow_reads_only`

Preserve read-only access when equal roots have conflicting write permissions.

- decorated by: `pytest.mark.unit`
- instantiates: `lychd.domain.sandbox.paths.policy.AccessPolicy`, `lychd.domain.sandbox.paths.policy.AccessRoot`
- calls: `pytest.raises`, `lychd.domain.sandbox.paths.guard.check_access`
- reads: `lychd.domain.sandbox.paths.guard.AccessDeniedError`
- parameters: `tmp_path` (Path)
- local variables: `policy`, `target`

### def `test_spelling_variants_preserve_restrictions(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None` · line 70

id: `tests.unit.domain.sandbox.paths.test_guard.test_spelling_variants_preserve_restrictions`

Apply restrictions to canonical spelling aliases where the OS may treat them as equivalent.

- decorated by: `pytest.mark.unit`
- instantiates: `lychd.domain.sandbox.paths.policy.AccessPolicy`, `lychd.domain.sandbox.paths.policy.AccessRoot`
- calls: `pytest.raises`, `lychd.domain.sandbox.paths.guard.check_access`
- reads: `lychd.domain.sandbox.paths.guard.AccessDeniedError`
- parameters: `monkeypatch` (pytest.MonkeyPatch), `tmp_path` (Path)
- local variables: `policy`, `reference`

### def `test_missing_root_approves_only_one_path(tmp_path: Path) -> None` · line 96

id: `tests.unit.domain.sandbox.paths.test_guard.test_missing_root_approves_only_one_path`

Keep a grant for a new file from applying to the contents of a directory created later.

- decorated by: `pytest.mark.unit`
- instantiates: `lychd.domain.sandbox.paths.policy.AccessPolicy`, `lychd.domain.sandbox.paths.policy.AccessRoot`
- calls: `pytest.raises`, `lychd.domain.sandbox.paths.guard.check_access`
- reads: `lychd.domain.sandbox.paths.guard.AccessDeniedError`
- parameters: `tmp_path` (Path)
- local variables: `policy`, `target`

### def `test_literal_home_argument(tmp_path: Path) -> None` · line 112

id: `tests.unit.domain.sandbox.paths.test_guard.test_literal_home_argument`

Keep a leading tilde literal in a command argument handled without a shell.

- decorated by: `pytest.mark.unit`
- calls: `lychd.domain.sandbox.paths.guard.resolve_path`
- parameters: `tmp_path` (Path)

## Call graph (internal only, first 60 edges)

```mermaid
flowchart LR
  n0["test_default_deny"] -->|calls| n1["domain.sandbox.paths.guard.check_access"]
  n0["test_default_deny"] -->|instantiates| n2["domain.sandbox.paths.policy.AccessPolicy"]
  n3["test_nested_roots_and_explicit_denials"] -->|calls| n1["domain.sandbox.paths.guard.check_access"]
  n3["test_nested_roots_and_explicit_denials"] -->|instantiates| n2["domain.sandbox.paths.policy.AccessPolicy"]
  n3["test_nested_roots_and_explicit_denials"] -->|instantiates| n4["domain.sandbox.paths.policy.AccessRoot"]
  n5["test_conflicting_roots_allow_reads_only"] -->|calls| n1["domain.sandbox.paths.guard.check_access"]
  n5["test_conflicting_roots_allow_reads_only"] -->|instantiates| n2["domain.sandbox.paths.policy.AccessPolicy"]
  n5["test_conflicting_roots_allow_reads_only"] -->|instantiates| n4["domain.sandbox.paths.policy.AccessRoot"]
  n6["test_spelling_variants_preserve_restrictions"] -->|calls| n1["domain.sandbox.paths.guard.check_access"]
  n6["test_spelling_variants_preserve_restrictions"] -->|instantiates| n2["domain.sandbox.paths.policy.AccessPolicy"]
  n6["test_spelling_variants_preserve_restrictions"] -->|instantiates| n4["domain.sandbox.paths.policy.AccessRoot"]
  n7["test_missing_root_approves_only_one_path"] -->|calls| n1["domain.sandbox.paths.guard.check_access"]
  n7["test_missing_root_approves_only_one_path"] -->|instantiates| n2["domain.sandbox.paths.policy.AccessPolicy"]
  n7["test_missing_root_approves_only_one_path"] -->|instantiates| n4["domain.sandbox.paths.policy.AccessRoot"]
  n8["test_literal_home_argument"] -->|calls| n9["domain.sandbox.paths.guard.resolve_path"]
```

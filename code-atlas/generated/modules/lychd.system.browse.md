# `lychd.system.browse`

File: `src/backend/lychd/system/browse.py` (93 lines) · group: source

> List files and directories visible to the current process with `list_folder`.

## Imports

Internal: none

External packages: `collections`, `dataclasses`, `heapq`, `os`, `pathlib`, `typing`

Imported lazily (inside a function or `TYPE_CHECKING`): none

Imported by: `lychd.domain.altar.nexus.sandbox.paths.controllers`, `tests.integration.system.test_browse`

## Symbols

### class `FolderEntry` · line 14

id: `lychd.system.browse.FolderEntry`

A directory entry with its name, absolute path and target kind.

- decorated by: `dataclasses.dataclass`
- reads: `pathlib.Path`
- reads by: `lychd.system.browse.FolderListing`
- instantiates by: `lychd.system.browse._entries`, `tests.integration.system.test_browse.test_sorted_visible_entries_and_limits`

### field `name: str` · line 17

id: `lychd.system.browse.FolderEntry.name`


### field `path: Path` · line 18

id: `lychd.system.browse.FolderEntry.path`


### field `kind: EntryKind` · line 19

id: `lychd.system.browse.FolderEntry.kind`


### class `FolderListing` · line 23

id: `lychd.system.browse.FolderListing`

A resolved directory, its optional parent and the first entries in display order.

- decorated by: `dataclasses.dataclass`
- reads: `pathlib.Path`, `lychd.system.browse.FolderEntry`
- annotated as by: `lychd.domain.altar.nexus.sandbox.paths.controllers.build_paths_routes.browse`, `lychd.system.browse.list_folder`
- instantiates by: `lychd.system.browse.list_folder`

### field `path: Path` · line 26

id: `lychd.system.browse.FolderListing.path`


### field `parent: Path | None` · line 27

id: `lychd.system.browse.FolderListing.parent`


### field `entries: tuple[FolderEntry, ...]` · line 28

id: `lychd.system.browse.FolderListing.entries`


### field `truncated: bool` · line 29

id: `lychd.system.browse.FolderListing.truncated`


### def `_entries(items: Iterator[os.DirEntry[str]], *, show_hidden: bool) -> Iterator[FolderEntry]` · line 32

id: `lychd.system.browse._entries`

Select regular files and directories, following links to determine their kind.

- instantiates: `lychd.system.browse.FolderEntry`
- calls: `pathlib.Path`
- calls by: `lychd.system.browse.list_folder`
- parameters: `items` (Iterator[os.DirEntry[str]]), `show_hidden` (bool)
- local variables: `item`

### def `list_folder(raw: str | Path, *, show_hidden: bool=False, limit: int=500) -> FolderListing` · line 54

id: `lychd.system.browse.list_folder`

Read one directory's metadata, ordering directories first and then files by name.

- instantiates: `lychd.system.browse.FolderListing`
- calls: `heapq.nsmallest`, `os.scandir`, `pathlib.Path`, `lychd.system.browse._entries`
- annotated as: `lychd.system.browse.FolderListing`
- calls by: `lychd.domain.altar.nexus.sandbox.paths.controllers.build_paths_routes.browse`, `tests.integration.system.test_browse.test_home_and_relative_paths`, `tests.integration.system.test_browse.test_native_errors_and_empty_limit`, `tests.integration.system.test_browse.test_sorted_visible_entries_and_limits`, `tests.integration.system.test_browse.test_symlink_targets_determine_kind`
- parameters: `limit` (int), `raw` (str | Path), `show_hidden` (bool)
- local variables: `items`, `msg`, `path`, `selected`

## Call graph (internal only, first 60 edges)

```mermaid
flowchart LR
  n0["_entries"] -->|instantiates| n1["system.browse.FolderEntry"]
  n2["list_folder"] -->|instantiates| n3["system.browse.FolderListing"]
  n2["list_folder"] -->|calls| n0["system.browse._entries"]
```

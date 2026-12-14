# `lychd.system.windows.file_handle`

File: `src/backend/lychd/system/windows/file_handle.py` (35 lines) · group: source

> Resolve the final Windows path from the same open handle used to read a Nexus preview.

## Imports

Internal: none

External packages: `ctypes`, `msvcrt`, `pathlib`, `sys`

Imported lazily (inside a function or `TYPE_CHECKING`): `ctypes`, `msvcrt`

Imported by: `lychd.system.file_preview`

## Symbols

### def `opened_path(fd: int) -> Path` · line 7

id: `lychd.system.windows.file_handle.opened_path`

Resolve junctions and symlinks using the open Windows handle.

- calls: `ctypes.WinDLL`, `ctypes.WinError`, `ctypes.create_unicode_buffer`, `ctypes.get_last_error`, `msvcrt.get_osfhandle`, `pathlib.Path`
- reads: `ctypes.wintypes.DWORD`, `ctypes.wintypes.HANDLE`, `ctypes.wintypes.LPWSTR`, `sys.platform`
- calls by: `lychd.system.file_preview._opened_path`
- parameters: `fd` (int)
- local variables: `buffer`, `get_path`, `length`, `path`

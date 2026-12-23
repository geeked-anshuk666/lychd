"""Read deployment credentials from the files that the container runtime mounts."""

from __future__ import annotations

from pathlib import Path
from typing import Final

SECRETS_DIR: Final = Path("/run/secrets")
MAX_SECRET_BYTES: Final = 64 * 1024


class SecretFileError(Exception):
    """A credential file is missing, unreadable or unusable.

    The message names the secret and its location. It never contains the secret's value.
    """


def read_secret_file(name: str, directory: Path = SECRETS_DIR) -> str:
    """Read one credential from a mounted secret file.

    Args:
        name (str): File name of the secret inside the directory. It must not contain a path separator.
        directory (Path): Folder that holds the mounted secrets.

    Returns:
        str: The file's content without its final line break.

    Raises:
        SecretFileError: The name is not a plain file name, or the file is missing, not a regular file,
            too large, empty, not UTF-8 or unreadable.
    """
    if not name or name in {".", ".."} or "/" in name or "\\" in name or "\0" in name:
        msg = f"Secret name {name!r} must be a plain file name."
        raise SecretFileError(msg)

    path = directory / name
    try:
        if not path.is_file():
            msg = f"Secret file {path} is missing or is not a regular file."
            raise SecretFileError(msg)
        raw = path.read_bytes()
    except OSError as error:
        msg = f"Secret file {path} cannot be read: {error.strerror or type(error).__name__}."
        raise SecretFileError(msg) from None

    if len(raw) > MAX_SECRET_BYTES:
        msg = f"Secret file {path} is larger than {MAX_SECRET_BYTES} bytes."
        raise SecretFileError(msg)
    try:
        text = raw.decode("utf-8")
    except UnicodeDecodeError:
        msg = f"Secret file {path} is not valid UTF-8."
        raise SecretFileError(msg) from None

    value = text.removesuffix("\n").removesuffix("\r")
    if not value:
        msg = f"Secret file {path} is empty."
        raise SecretFileError(msg)
    return value

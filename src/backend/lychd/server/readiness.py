"""Answer whether Vessel is ready for work, without changing anything."""

from __future__ import annotations

import asyncio
from dataclasses import dataclass
from http import HTTPStatus
from typing import TYPE_CHECKING, Any, Final

from litestar import get
from litestar.plugins.problem_details import ProblemDetailsException
from sqlalchemy.ext.asyncio import AsyncEngine

from lychd.db.schema import check_schema
from lychd.server.ghoul_state import is_operational, read_state

if TYPE_CHECKING:
    from pathlib import Path

    from litestar.handlers import HTTPRouteHandler
    from sqlalchemy.ext.asyncio import AsyncEngine

CHECK_TIMEOUT: Final = 3.0


@dataclass(frozen=True, slots=True)
class ReadinessCheck:
    """Outcome of one readiness check.

    Attributes:
        name (str): Which part was checked.
        ok (bool): Whether it is fine.
        message (str): Short explanation, safe to show to anyone who can reach the endpoint.
    """

    name: str
    ok: bool
    message: str


async def check_database(engine: AsyncEngine | None, *, timeout: float = CHECK_TIMEOUT) -> list[ReadinessCheck]:  # noqa: ASYNC109 - The bound is applied with asyncio.timeout below.
    """Check that PostgreSQL answers and that its schema matches this release.

    Args:
        engine (AsyncEngine | None): Engine for the runtime role, or None when PostgreSQL is not configured.
        timeout (float): Seconds to wait for the database before reporting it unreachable.

    Returns:
        list[ReadinessCheck]: A `database` check, plus a `schema` check when the database answered.
    """
    if engine is None:
        return [ReadinessCheck("database", ok=False, message="PostgreSQL is not configured.")]
    try:
        async with asyncio.timeout(timeout), engine.connect() as connection:
            schema = await check_schema(connection)
    except Exception as error:  # noqa: BLE001 - A failed check must never become a crash.
        reason = "timed out" if isinstance(error, TimeoutError) else type(error).__name__
        return [ReadinessCheck("database", ok=False, message=f"PostgreSQL did not answer ({reason}).")]
    return [
        ReadinessCheck("database", ok=True, message="PostgreSQL answered."),
        ReadinessCheck("schema", ok=schema.ready, message=schema.message),
    ]


def check_ghoul(state_dir: Path | None = None) -> ReadinessCheck:
    """Check the state that the supervisor recorded for the Ghoul.

    Args:
        state_dir (Path | None): Folder of the state file. Omission uses the default folder.

    Returns:
        ReadinessCheck: Fine only while the Ghoul runs and the supervisor's heartbeat is recent.
    """
    state = read_state(state_dir)
    if is_operational(state):
        return ReadinessCheck("ghoul", ok=True, message="The Ghoul is running.")
    phase = "no state reported" if state is None else f"phase {state.phase.value}"
    return ReadinessCheck("ghoul", ok=False, message=f"The Ghoul is not operational ({phase}).")


def to_response(checks: list[ReadinessCheck]) -> dict[str, Any]:
    """Return the body for a ready Vessel, or raise Problem Details for one that is not.

    Args:
        checks (list[ReadinessCheck]): Every check that ran.

    Returns:
        dict[str, Any]: The `ready` status and each check.

    Raises:
        ProblemDetailsException: At least one check failed. The status is 503.
    """
    listed = [{"name": check.name, "ok": check.ok, "message": check.message} for check in checks]
    failed = [check.name for check in checks if not check.ok]
    if failed:
        raise ProblemDetailsException(
            status_code=HTTPStatus.SERVICE_UNAVAILABLE,
            title="Not ready",
            detail=f"Vessel is not ready: {', '.join(failed)}.",
            extra={"checks": listed},
        )
    return {"status": "ready", "checks": listed}


def build_ready_route(*, database: bool, state_dir: Path | None = None) -> HTTPRouteHandler:
    """Create the `GET /health/ready` handler.

    Args:
        database (bool): Whether the application has a database engine to inject.
        state_dir (Path | None): Folder of the Ghoul state file. Omission uses the default folder.

    Returns:
        HTTPRouteHandler: Public route that reads state only. It never enqueues a job or restarts a service.
    """
    description = "Check whether Vessel can take work. It reads state and changes nothing."

    async def ready_with_database(db_engine: Any) -> dict[str, Any]:
        """Report readiness using the application's database engine.

        Args:
            db_engine (Any): The AsyncEngine that the SQLAlchemy plugin injects.

        Returns:
            dict[str, Any]: The `ready` status and each check.
        """
        return to_response([*await check_database(db_engine), check_ghoul(state_dir)])

    async def ready_without_database() -> dict[str, Any]:
        """Report that PostgreSQL is not configured.

        Returns:
            dict[str, Any]: Never returns normally, because without a database Vessel is not ready.
        """
        return to_response([*await check_database(None), check_ghoul(state_dir)])

    handler = ready_with_database if database else ready_without_database
    return get("/health/ready", operation_id="ready", description=description, security=[])(handler)

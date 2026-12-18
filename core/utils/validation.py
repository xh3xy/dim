from datetime import datetime, timezone
from typing import Annotated
from pydantic import PlainSerializer


def _iso_z(dt: datetime) -> str:
    return (
        dt.astimezone(timezone.utc)
        .isoformat(timespec="milliseconds")
        .replace("+00:00", "Z")
    )


utc_datetime = Annotated[datetime, PlainSerializer(_iso_z, return_type=str)]

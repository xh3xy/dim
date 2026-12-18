from collections.abc import Callable

MEDIA_LOCATION_CANDIDATES = ["/data", "/usr/src/app/upload"]
MEDIA_LOCATION_FALLBACK = "/usr/src/app/upload"


def detect_media_location(
    media_location: str | None,
    exists: Callable[[str], bool],
) -> str:
    if media_location:
        return media_location

    targets: list[str] = []

    for candidate in MEDIA_LOCATION_CANDIDATES:
        if exists(candidate):
            targets.append(candidate)

    if len(targets) == 1:
        return targets[0]

    return MEDIA_LOCATION_FALLBACK


# func getBackupsStatePath

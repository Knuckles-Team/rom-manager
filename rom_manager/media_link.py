"""The shared media-item link key the ROM list carries (SCION-SOURCE-INGEST-R926.15).

The ``media-library-link`` contract keys a media item by the SHA-256 of
``kind|title|year``. This module only assembles that raw string from a ROM record;
the contract's own normalizer folds the title and mints the key, so no key rule is
repeated here. The year is the metadata first release date, which RomM always
reports as a Unix timestamp in milliseconds.
"""

from __future__ import annotations

from datetime import UTC, datetime
from typing import Any

#: The ROM field the declared games source reads the key from.
LINK_KEY_FIELD = "MediaLinkKey"


def _release_year(value: Any) -> str | None:
    if isinstance(value, bool) or not isinstance(value, int | float):
        return None
    try:
        return str(datetime.fromtimestamp(value / 1000, UTC).year)
    except (OverflowError, OSError, ValueError):
        return None


def media_link_key(rom: dict[str, Any]) -> str | None:
    """``game|title|year`` for a ROM that names a title and a release date, else ``None``."""
    title = str(rom.get("name") or "").strip()
    metadata = rom.get("metadatum")
    released = (
        metadata.get("first_release_date") if isinstance(metadata, dict) else None
    )
    year = _release_year(released)
    if not title or year is None:
        return None
    return f"game|{title}|{year}"


def with_media_link_keys(result: Any) -> Any:
    """``result`` with the link key set on every ROM that has one."""
    page = result.get("items") if isinstance(result, dict) else result
    for rom in page if isinstance(page, list) else ():
        if isinstance(rom, dict):
            key = media_link_key(rom)
            if key is not None:
                rom[LINK_KEY_FIELD] = key
    return result

"""MySQL identifier quoting."""

from __future__ import annotations


def quote_identifier(name: str) -> str:
    """Return a backtick-quoted MySQL identifier."""
    escaped = name.replace("`", "``")
    return f"`{escaped}`"

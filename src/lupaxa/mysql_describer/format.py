"""Text formatting for table descriptions."""

from __future__ import annotations

import re

_DESCRIBE_HEADERS = ("Field", "Type", "Null", "Key", "Default", "Extra")
_TYPE_COMMENT_RE = re.compile(r"/\*.*?\*/")


def strip_mysql_type_comment(column_type: str) -> str:
    """Remove inline MySQL comments from a column type string."""
    return _TYPE_COMMENT_RE.sub("", column_type).strip()


def format_text_table(headers: tuple[str, ...], rows: list[tuple[str, ...]]) -> str:
    """Format rows as a fixed-width pipe-separated text table."""
    widths = [len(h) for h in headers]
    for row in rows:
        for index, cell in enumerate(row):
            widths[index] = max(widths[index], len(cell))
    separator = "-+-".join("-" * width for width in widths)

    def format_row(cells: tuple[str, ...]) -> str:
        return " | ".join(cell.ljust(widths[index]) for index, cell in enumerate(cells))

    lines = [format_row(headers), separator]
    lines.extend(format_row(row) for row in rows)
    return "\n".join(lines)


def format_describe_rows(rows: list[dict[str, object]]) -> str:
    """Format DESCRIBE result rows as a text table."""
    table_rows: list[tuple[str, ...]] = []
    for row in rows:
        default = row.get("Default")
        default_str = "" if default is None else str(default)
        table_rows.append(
            (
                str(row["Field"]),
                strip_mysql_type_comment(str(row["Type"])),
                str(row["Null"]),
                str(row["Key"]),
                default_str,
                str(row["Extra"]),
            )
        )
    return format_text_table(_DESCRIBE_HEADERS, table_rows)

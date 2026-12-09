"""Description formatting helpers."""

from __future__ import annotations

from lupaxa.mysql_describer.format import format_describe_rows, format_text_table, strip_mysql_type_comment


def test_strip_mysql_type_comment() -> None:
    assert strip_mysql_type_comment("int(11) /*integer*/") == "int(11)"


def test_format_text_table_aligns_columns() -> None:
    table = format_text_table(("A", "B"), [("x", "yy"), ("aaa", "b")])
    assert "A   | B " in table
    assert "aaa | b" in table


def test_format_describe_rows() -> None:
    rows = [
        {
            "Field": "id",
            "Type": "int(11) /*integer*/",
            "Null": "NO",
            "Key": "PRI",
            "Default": None,
            "Extra": "auto_increment",
        }
    ]
    rendered = format_describe_rows(rows)
    assert "Field | Type    | Null | Key | Default | Extra" in rendered
    assert "id    | int(11) | NO   | PRI |         | auto_increment" in rendered

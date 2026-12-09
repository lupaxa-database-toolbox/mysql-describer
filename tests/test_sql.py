"""MySQL identifier quoting."""

from __future__ import annotations

from lupaxa.mysql_describer.sql import quote_identifier


def test_quote_simple_identifier() -> None:
    assert quote_identifier("users") == "`users`"


def test_quote_identifier_with_backticks() -> None:
    assert quote_identifier("weird`name") == "`weird``name`"

"""Describe MySQL database tables.

The PyPI distribution name is ``lupaxa-mysql-describer``. Import this package
as ``lupaxa.mysql_describer``.
"""

from __future__ import annotations

from lupaxa.mysql_describer.describer import DatabaseDescriber
from lupaxa.mysql_describer.format import format_describe_rows, format_text_table, strip_mysql_type_comment
from lupaxa.mysql_describer.sql import quote_identifier
from lupaxa.mysql_describer.version import __version__, get_version

__all__ = [
    "DatabaseDescriber",
    "__version__",
    "format_describe_rows",
    "format_text_table",
    "get_version",
    "quote_identifier",
    "strip_mysql_type_comment",
]

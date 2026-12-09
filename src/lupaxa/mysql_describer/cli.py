"""Command-line interface for mysql-describer."""

from __future__ import annotations

import argparse

from lupaxa.mysql_describer.describer import DatabaseDescriber


def build_parser() -> argparse.ArgumentParser:
    """Build the argument parser for the CLI."""
    parser = argparse.ArgumentParser(description="Describe MySQL database tables.")
    parser.add_argument("--username", required=True, help="Username for the MySQL database")
    parser.add_argument("--password", required=True, help="Password for the MySQL database")
    parser.add_argument("--database", required=True, help="Name of the MySQL database")
    parser.add_argument("--hostname", required=True, help="Hostname of the MySQL database server")
    parser.add_argument("--port", type=int, default=3306, help="Port number for the MySQL database server (default: 3306)")
    parser.add_argument("--output", help="Output filename (optional, if not provided will print to screen)")
    parser.add_argument("--tables", help="Comma-separated list of table names to describe (optional, if not provided will describe all tables)")
    return parser


def main(argv: list[str] | None = None) -> None:
    """Run the mysql-describer CLI."""
    args = build_parser().parse_args(argv)
    describer = DatabaseDescriber(
        username=args.username,
        password=args.password,
        database=args.database,
        hostname=args.hostname,
        port=args.port,
        output=args.output,
        tables=args.tables,
    )
    try:
        describer.display_description()
    finally:
        describer.close_connection()

"""Connect to MySQL and describe database tables."""

from __future__ import annotations

import sys
from typing import Any, cast

import mysql.connector
from mysql.connector import errorcode
from mysql.connector.connection import MySQLConnection
from mysql.connector.cursor import MySQLCursorDict

from lupaxa.mysql_describer.format import format_describe_rows
from lupaxa.mysql_describer.sql import quote_identifier


class DatabaseDescriber:
    """Describe tables in a MySQL database."""

    def __init__(
        self,
        *,
        username: str,
        password: str,
        database: str,
        hostname: str,
        port: int = 3306,
        output: str | None = None,
        tables: str | None = None,
    ) -> None:
        self.credentials = {
            "username": username,
            "password": password,
            "database": database,
            "hostname": hostname,
            "port": port,
        }
        self.output = output
        self.tables = [name.strip() for name in tables.split(",") if name.strip()] if tables else None
        self.dbh: MySQLConnection | None = None
        self.cursor: MySQLCursorDict | None = None

    def connect_to_database(self) -> None:
        """Open a connection to the MySQL database."""
        try:
            self.dbh = cast(
                MySQLConnection,
                mysql.connector.connect(
                    host=str(self.credentials["hostname"]),
                    user=str(self.credentials["username"]),
                    password=str(self.credentials["password"]),
                    database=str(self.credentials["database"]),
                    port=int(cast(int | str, self.credentials["port"])),
                ),
            )
            self.cursor = cast(MySQLCursorDict, self.dbh.cursor(dictionary=True))
        except mysql.connector.Error as err:
            if err.errno == errorcode.ER_ACCESS_DENIED_ERROR:
                print("Something is wrong with your user name or password")
            elif err.errno == errorcode.ER_BAD_DB_ERROR:
                print("Database does not exist")
            else:
                print(err)
            sys.exit(1)

    def get_tables(self) -> list[str]:
        """Return explicit table names or list every table in the database."""
        if self.tables:
            return self.tables
        assert self.cursor is not None
        self.cursor.execute("SHOW TABLES")
        database_name = str(self.credentials["database"])
        key = f"Tables_in_{database_name}"
        return [str(cast(dict[str, Any], table)[key]) for table in self.cursor.fetchall()]

    def describe_table(self, table: str) -> str:
        """Return a text table describing one database table."""
        assert self.cursor is not None
        self.cursor.execute(f"DESCRIBE {quote_identifier(table)}")
        description = [cast(dict[str, Any], row) for row in self.cursor.fetchall()]
        return format_describe_rows(description)

    def render_description(self) -> str:
        """Connect, describe tables, and return the full report text."""
        self.connect_to_database()
        parts: list[str] = []
        for table in self.get_tables():
            parts.append(f"\nTable: {table}\n")
            parts.append(self.describe_table(table))
            parts.append("")
        return "\n".join(parts).rstrip() + "\n"

    def display_description(self) -> None:
        """Print or write the database and table descriptions."""
        report = self.render_description()
        if self.output:
            with open(self.output, "w", encoding="utf-8") as outfile:
                outfile.write(report)
        else:
            print(report, end="")

    def close_connection(self) -> None:
        """Close the database connection."""
        if self.cursor:
            self.cursor.close()
        if self.dbh:
            self.dbh.close()

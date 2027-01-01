import sqlite3
from pathlib import Path

SCHEMA_PATH = Path(__file__).parent / "schema.sql"


def get_connection(database_path):
    connection = sqlite3.connect(database_path)
    connection.row_factory = sqlite3.Row
    connection.execute("PRAGMA foreign_keys = ON")
    return connection


def add_missing_columns(connection):
    columns = [row["name"] for row in connection.execute("PRAGMA table_info(plants)")]

    if "note" not in columns:
        connection.execute("ALTER TABLE plants ADD COLUMN note TEXT NOT NULL DEFAULT ''")


def init_db(database_path):
    connection = get_connection(database_path)
    connection.executescript(SCHEMA_PATH.read_text())
    add_missing_columns(connection)
    connection.commit()
    connection.close()
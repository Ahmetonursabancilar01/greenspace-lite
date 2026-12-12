import sqlite3

import pytest

from db import get_connection, init_db


def test_init_db_creates_users_table(tmp_path):
    database_path = tmp_path / "test.db"
    init_db(database_path)

    connection = get_connection(database_path)
    columns = [row["name"] for row in connection.execute("PRAGMA table_info(users)")]
    connection.close()

    assert columns == ["id", "email", "password_hash", "created_at"]


def test_email_must_be_unique(tmp_path):
    database_path = tmp_path / "test.db"
    init_db(database_path)

    connection = get_connection(database_path)
    connection.execute(
        "INSERT INTO users (email, password_hash) VALUES (?, ?)",
        ("user@example.com", "hash"),
    )

    with pytest.raises(sqlite3.IntegrityError):
        connection.execute(
            "INSERT INTO users (email, password_hash) VALUES (?, ?)",
            ("user@example.com", "hash"),
        )

    connection.close()
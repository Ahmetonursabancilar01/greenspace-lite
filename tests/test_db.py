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


def test_init_db_creates_plants_table(tmp_path):
    database_path = tmp_path / "test.db"
    init_db(database_path)

    connection = get_connection(database_path)
    columns = [row["name"] for row in connection.execute("PRAGMA table_info(plants)")]
    connection.close()

    assert columns == [
        "id",
        "user_id",
        "name",
        "watering_interval_days",
        "last_watered",
        "note",
    ]


def test_plant_interval_must_be_positive(tmp_path):
    database_path = tmp_path / "test.db"
    init_db(database_path)

    connection = get_connection(database_path)
    connection.execute(
        "INSERT INTO users (email, password_hash) VALUES (?, ?)",
        ("user@example.com", "hash"),
    )

    with pytest.raises(sqlite3.IntegrityError):
        connection.execute(
            "INSERT INTO plants (user_id, name, watering_interval_days, last_watered)"
            " VALUES (?, ?, ?, ?)",
            (1, "Fern", 0, "2026-12-28"),
        )

    connection.close()


def test_plant_needs_an_existing_user(tmp_path):
    database_path = tmp_path / "test.db"
    init_db(database_path)

    connection = get_connection(database_path)

    with pytest.raises(sqlite3.IntegrityError):
        connection.execute(
            "INSERT INTO plants (user_id, name, watering_interval_days, last_watered)"
            " VALUES (?, ?, ?, ?)",
            (999, "Fern", 7, "2026-12-28"),
        )

    connection.close()


def test_init_db_adds_the_note_column_to_an_old_plants_table(tmp_path):
    database_path = tmp_path / "old.db"
    old_connection = sqlite3.connect(database_path)
    old_connection.executescript(
        """
        CREATE TABLE users (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            email TEXT NOT NULL UNIQUE,
            password_hash TEXT NOT NULL,
            created_at TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP
        );
        CREATE TABLE plants (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            user_id INTEGER NOT NULL REFERENCES users (id),
            name TEXT NOT NULL,
            watering_interval_days INTEGER NOT NULL CHECK (watering_interval_days > 0),
            last_watered TEXT NOT NULL
        );
        INSERT INTO users (email, password_hash) VALUES ('a@example.com', 'hash');
        INSERT INTO plants (user_id, name, watering_interval_days, last_watered)
            VALUES (1, 'Fern', 7, '2026-12-01');
        """
    )
    old_connection.commit()
    old_connection.close()

    init_db(database_path)

    connection = get_connection(database_path)
    columns = [row["name"] for row in connection.execute("PRAGMA table_info(plants)")]
    plant = connection.execute("SELECT name, note FROM plants").fetchone()
    connection.close()

    assert "note" in columns
    assert plant["name"] == "Fern"
    assert plant["note"] == ""
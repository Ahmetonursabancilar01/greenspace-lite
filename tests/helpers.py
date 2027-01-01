from db import get_connection


def get_user_id(app, email):
    connection = get_connection(app.config["DATABASE"])
    user = connection.execute(
        "SELECT id FROM users WHERE email = ?", (email,)
    ).fetchone()
    connection.close()
    return user["id"]


def insert_user(app, email):
    connection = get_connection(app.config["DATABASE"])
    cursor = connection.execute(
        "INSERT INTO users (email, password_hash) VALUES (?, ?)", (email, "hash")
    )
    connection.commit()
    user_id = cursor.lastrowid
    connection.close()
    return user_id


def insert_plant(app, user_id, name, interval, last_watered, note=""):
    connection = get_connection(app.config["DATABASE"])
    cursor = connection.execute(
        "INSERT INTO plants (user_id, name, watering_interval_days, last_watered, note)"
        " VALUES (?, ?, ?, ?, ?)",
        (user_id, name, interval, last_watered, note),
    )
    connection.commit()
    plant_id = cursor.lastrowid
    connection.close()
    return plant_id


def get_plant(app, plant_id):
    connection = get_connection(app.config["DATABASE"])
    plant = connection.execute(
        "SELECT * FROM plants WHERE id = ?", (plant_id,)
    ).fetchone()
    connection.close()
    return plant


def get_all_plants(app):
    connection = get_connection(app.config["DATABASE"])
    plants = connection.execute("SELECT * FROM plants").fetchall()
    connection.close()
    return plants
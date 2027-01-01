from datetime import date, timedelta

from flask import (
    Blueprint,
    abort,
    current_app,
    g,
    redirect,
    render_template,
    request,
    url_for,
)

from auth import login_required
from db import get_connection

bp = Blueprint("plants", __name__)

MAX_NOTE_LENGTH = 200


def parse_interval(text):
    if text.isdecimal() and int(text) > 0:
        return int(text)
    return None


def read_plant_form():
    name = request.form.get("name", "").strip()
    interval = parse_interval(request.form.get("watering_interval_days", "").strip())
    note = request.form.get("note", "").strip()

    if not name:
        return name, interval, note, "Plant name cannot be empty."
    if interval is None:
        return (
            name,
            interval,
            note,
            "Watering interval must be a positive whole number of days.",
        )
    if len(note) > MAX_NOTE_LENGTH:
        return (
            name,
            interval,
            note,
            f"Care note must be at most {MAX_NOTE_LENGTH} characters.",
        )
    return name, interval, note, None


def calculate_status(last_watered, interval_days, today):
    next_watering = last_watered + timedelta(days=interval_days)
    status = "Needs Watering" if next_watering <= today else "Healthy"
    return status, next_watering


def get_plants_with_status(database_path, user_id, today=None):
    today = today or date.today()

    connection = get_connection(database_path)
    rows = connection.execute(
        "SELECT id, name, watering_interval_days, last_watered, note"
        " FROM plants WHERE user_id = ? ORDER BY name",
        (user_id,),
    ).fetchall()
    connection.close()

    user_plants = []
    for row in rows:
        last_watered = date.fromisoformat(row["last_watered"])
        status, next_watering = calculate_status(
            last_watered, row["watering_interval_days"], today
        )
        user_plants.append(
            {
                "id": row["id"],
                "name": row["name"],
                "interval_days": row["watering_interval_days"],
                "last_watered": last_watered,
                "next_watering": next_watering,
                "status": status,
                "note": row["note"],
            }
        )
    return user_plants


def get_own_plant(plant_id):
    connection = get_connection(current_app.config["DATABASE"])
    plant = connection.execute(
        "SELECT id, name, watering_interval_days, note FROM plants"
        " WHERE id = ? AND user_id = ?",
        (plant_id, g.user["id"]),
    ).fetchone()
    connection.close()

    if plant is None:
        abort(404)
    return plant


@bp.route("/plants/add", methods=["GET", "POST"])
@login_required
def add_plant():
    error = None

    if request.method == "POST":
        name, interval, note, error = read_plant_form()

        if error is None:
            connection = get_connection(current_app.config["DATABASE"])
            connection.execute(
                "INSERT INTO plants"
                " (user_id, name, watering_interval_days, last_watered, note)"
                " VALUES (?, ?, ?, ?, ?)",
                (g.user["id"], name, interval, date.today().isoformat(), note),
            )
            connection.commit()
            connection.close()
            return redirect(url_for("dashboard"))

    return render_template("add_plant.html", error=error)


@bp.route("/plants/<int:plant_id>/water", methods=["POST"])
@login_required
def water_plant(plant_id):
    connection = get_connection(current_app.config["DATABASE"])
    cursor = connection.execute(
        "UPDATE plants SET last_watered = ? WHERE id = ? AND user_id = ?",
        (date.today().isoformat(), plant_id, g.user["id"]),
    )
    connection.commit()
    updated = cursor.rowcount
    connection.close()

    if updated == 0:
        abort(404)

    return redirect(url_for("dashboard"))


@bp.route("/plants/<int:plant_id>/edit", methods=["GET", "POST"])
@login_required
def edit_plant(plant_id):
    plant = get_own_plant(plant_id)
    error = None
    name = plant["name"]
    interval_text = str(plant["watering_interval_days"])
    note = plant["note"]

    if request.method == "POST":
        name, interval, note, error = read_plant_form()
        interval_text = request.form.get("watering_interval_days", "")

        if error is None:
            connection = get_connection(current_app.config["DATABASE"])
            connection.execute(
                "UPDATE plants SET name = ?, watering_interval_days = ?, note = ?"
                " WHERE id = ? AND user_id = ?",
                (name, interval, note, plant_id, g.user["id"]),
            )
            connection.commit()
            connection.close()
            return redirect(url_for("dashboard"))

    return render_template(
        "edit_plant.html",
        plant_id=plant_id,
        name=name,
        interval_text=interval_text,
        note=note,
        error=error,
    )


@bp.route("/plants/<int:plant_id>/delete", methods=["POST"])
@login_required
def delete_plant(plant_id):
    connection = get_connection(current_app.config["DATABASE"])
    cursor = connection.execute(
        "DELETE FROM plants WHERE id = ? AND user_id = ?",
        (plant_id, g.user["id"]),
    )
    connection.commit()
    deleted = cursor.rowcount
    connection.close()

    if deleted == 0:
        abort(404)

    return redirect(url_for("dashboard"))


def only_needing_water(user_plants):
    return [plant for plant in user_plants if plant["status"] == "Needs Watering"]
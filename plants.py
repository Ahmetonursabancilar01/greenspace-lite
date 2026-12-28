from datetime import date, timedelta

from flask import Blueprint, abort, current_app, g, redirect, render_template, request, url_for

from auth import login_required
from db import get_connection

bp = Blueprint("plants", __name__)


def parse_interval(text):
    if text.isdecimal() and int(text) > 0:
        return int(text)
    return None


def calculate_status(last_watered, interval_days, today):
    next_watering = last_watered + timedelta(days=interval_days)
    status = "Needs Watering" if next_watering <= today else "Healthy"
    return status, next_watering


def get_plants_with_status(database_path, user_id, today=None):
    today = today or date.today()

    connection = get_connection(database_path)
    rows = connection.execute(
        "SELECT id, name, watering_interval_days, last_watered"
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
            }
        )
    return user_plants


@bp.route("/plants/add", methods=["GET", "POST"])
@login_required
def add_plant():
    error = None

    if request.method == "POST":
        name = request.form.get("name", "").strip()
        interval = parse_interval(request.form.get("watering_interval_days", "").strip())

        if not name:
            error = "Plant name cannot be empty."
        elif interval is None:
            error = "Watering interval must be a positive whole number of days."
        else:
            connection = get_connection(current_app.config["DATABASE"])
            connection.execute(
                "INSERT INTO plants (user_id, name, watering_interval_days, last_watered)"
                " VALUES (?, ?, ?, ?)",
                (g.user["id"], name, interval, date.today().isoformat()),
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
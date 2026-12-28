from datetime import date

from flask import Blueprint, current_app, g, redirect, render_template, request, url_for

from auth import login_required
from db import get_connection

bp = Blueprint("plants", __name__)


def parse_interval(text):
    if text.isdecimal() and int(text) > 0:
        return int(text)
    return None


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
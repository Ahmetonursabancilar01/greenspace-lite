import re
import sqlite3

from flask import Blueprint, current_app, redirect, render_template, request, url_for
from werkzeug.security import generate_password_hash

from db import get_connection

bp = Blueprint("auth", __name__)

MIN_PASSWORD_LENGTH = 6
EMAIL_PATTERN = re.compile(r"^[^@\s]+@[^@\s]+\.[^@\s]+$")


def is_valid_email(email):
    return EMAIL_PATTERN.match(email) is not None


@bp.route("/register", methods=["GET", "POST"])
def register():
    error = None

    if request.method == "POST":
        email = request.form.get("email", "").strip().lower()
        password = request.form.get("password", "")

        if not is_valid_email(email):
            error = "Please enter a valid email address."
        elif len(password) < MIN_PASSWORD_LENGTH:
            error = f"Password must be at least {MIN_PASSWORD_LENGTH} characters."
        else:
            connection = get_connection(current_app.config["DATABASE"])
            try:
                connection.execute(
                    "INSERT INTO users (email, password_hash) VALUES (?, ?)",
                    (email, generate_password_hash(password)),
                )
                connection.commit()
            except sqlite3.IntegrityError:
                error = "This email is already registered."
            else:
                return redirect(url_for("home"))
            finally:
                connection.close()

    return render_template("register.html", error=error)
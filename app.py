import os

from flask import Flask, g, render_template

import auth
import plants
from db import init_db


def create_app(test_config=None):
    app = Flask(__name__)
    app.config["DATABASE"] = os.path.join(os.path.dirname(__file__), "database.db")
    app.config["SECRET_KEY"] = os.environ.get("SECRET_KEY") or os.urandom(24).hex()
    app.config["SESSION_COOKIE_SAMESITE"] = "Lax"

    if test_config is not None:
        app.config.update(test_config)

    init_db(app.config["DATABASE"])
    app.register_blueprint(auth.bp)
    app.register_blueprint(plants.bp)

    @app.route("/")
    def home():
        return "GreenSpace Lite"

    @app.route("/dashboard")
    @auth.login_required
    def dashboard():
        user_plants = plants.get_plants_with_status(
            app.config["DATABASE"], g.user["id"]
        )
        return render_template("dashboard.html", plants=user_plants)

    return app
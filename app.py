import os

from flask import Flask

import auth
from db import init_db


def create_app(test_config=None):
    app = Flask(__name__)
    app.config["DATABASE"] = os.path.join(os.path.dirname(__file__), "database.db")

    if test_config is not None:
        app.config.update(test_config)

    init_db(app.config["DATABASE"])
    app.register_blueprint(auth.bp)

    @app.route("/")
    def home():
        return "GreenSpace Lite"

    return app
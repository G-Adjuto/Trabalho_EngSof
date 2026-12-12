"""EstagioHub: busca e acompanhamento de estágios para estudantes de Ciência da Computação."""
import os

from flask import Flask

from . import db, routes

__version__ = "1.0.0"


def create_app(config=None):
    app = Flask(__name__)
    app.config["DATABASE"] = os.environ.get("ESTAGIOHUB_DB", "estagiohub.sqlite3")
    if config:
        app.config.update(config)
    db.init_app(app)
    app.register_blueprint(routes.bp)
    return app

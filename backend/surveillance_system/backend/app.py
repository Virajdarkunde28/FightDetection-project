import os

from flask import Flask
from flask_cors import CORS

from database import db
from config import DATABASE_PATH


def create_app():

    app = Flask(__name__)

    CORS(app)

    app.config[
        "SQLALCHEMY_DATABASE_URI"
    ] = f"sqlite:///{DATABASE_PATH}"

    app.config[
        "SQLALCHEMY_TRACK_MODIFICATIONS"
    ] = False

    db.init_app(app)

    with app.app_context():

        db.create_all()

    return app


app = create_app()

if __name__ == "__main__":

    app.run(
        host="0.0.0.0",
        port=5000,
        debug=True
    )   
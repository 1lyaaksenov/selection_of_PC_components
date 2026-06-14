from flask import Flask

from app.extensions import (
    db,
    jwt,
    bcrypt,
    cors
)

from app.config import Config
from app.routes import register_routes

import os


def create_app():

    app = Flask(__name__)

    app.config.from_object(Config)

    upload_folder = os.path.join(
        os.getcwd(),
        "uploads"
    )

    os.makedirs(
        upload_folder,
        exist_ok=True
    )

    app.config[
        "UPLOAD_FOLDER"
    ] = upload_folder

    db.init_app(app)

    jwt.init_app(app)

    bcrypt.init_app(app)

    cors.init_app(
        app,
        supports_credentials=True
    )

    register_routes(app)

    return app

from flask import Blueprint
from flask import current_app
from flask import send_from_directory

uploads_bp = Blueprint(
    "uploads",
    __name__
)


@uploads_bp.route(
    "/uploads/<path:filename>",
    methods=["GET"]
)
def uploaded_file(filename):

    return send_from_directory(
        current_app.config["UPLOAD_FOLDER"],
        filename
    )
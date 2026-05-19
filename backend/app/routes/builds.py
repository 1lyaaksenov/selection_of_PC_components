from flask import Blueprint, jsonify
from app.models import Build

builds_bp = Blueprint("builds", __name__)


@builds_bp.route("/")
def get_builds():
    builds = Build.query.all()

    return jsonify([
        {
            "id": b.id,
            "items": [i.product_id for i in b.items]
        } for b in builds
    ])

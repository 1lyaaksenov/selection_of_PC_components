from flask import Blueprint
from flask import jsonify

from app.models.category import Category


categories_bp = Blueprint(
    "categories",
    __name__,
    url_prefix="/api/categories"
)


@categories_bp.route("/", methods=["GET"])
def get_categories():

    categories = Category.query.all()

    return jsonify([
        {
            "id": category.id,
            "name": category.name
        }
        for category in categories
    ])
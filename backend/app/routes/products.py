from flask import Blueprint, jsonify
from app.models.product import Product

products_bp = Blueprint("products", __name__)


@products_bp.route("/")
def get_products():
    products = Product.query.all()
    return jsonify([
        {
            "id": p.id,
            "name": p.name,
            "price": p.price,
            "specs": [{s.key: s.value} for s in p.specs]
        } for p in products
    ])

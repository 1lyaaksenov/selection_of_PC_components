import os
import uuid
import json

from flask import Blueprint
from flask import jsonify
from flask import request
from flask import current_app

from flask_jwt_extended import jwt_required

from werkzeug.utils import secure_filename

from app.extensions import db

from app.models.product import Product
from app.models.category import Category
from app.models.supplier import Supplier


products_bp = Blueprint(
    "products",
    __name__
)


# =========================
# GET PRODUCTS
# =========================
@products_bp.route("/", methods=["GET"])
def get_products():

    products = Product.query.all()

    result = []

    for product in products:

        result.append({
            "id": product.id,

            "name": product.name,

            "description": product.description,

            "price": float(product.price),

            "specifications": product.specifications,

            "images": product.images,

            "category_id": product.category_id,

            "supplier_id": product.supplier_id,

            "category": (
                product.category.name
                if product.category
                else None
            ),

            "supplier": (
                product.supplier.name
                if product.supplier
                else None
            )
        })

    return jsonify(result), 200


# =========================
# CREATE PRODUCT
# =========================
@products_bp.route("/", methods=["POST"])
@jwt_required()
def create_product():

    data = request.get_json()

    product = Product(
        name=data.get("name"),

        description=data.get(
            "description"
        ),

        price=data.get("price"),

        specifications=data.get(
            "specifications",
            {}
        ),

        images=data.get(
            "images",
            []
        ),

        category_id=data.get(
            "category_id"
        ),

        supplier_id=data.get(
            "supplier_id"
        )
    )

    db.session.add(product)

    db.session.commit()

    return jsonify({
        "message": "Товар создан"
    }), 201


# =========================
# UPDATE PRODUCT
# =========================
@products_bp.route(
    "/<int:product_id>",
    methods=["PUT"]
)
@jwt_required()
def update_product(product_id):

    product = Product.query.get_or_404(
        product_id
    )

    data = request.get_json()

    product.name = data.get(
        "name",
        product.name
    )

    product.description = data.get(
        "description",
        product.description
    )

    product.price = data.get(
        "price",
        product.price
    )

    product.category_id = data.get(
        "category_id",
        product.category_id
    )

    product.supplier_id = data.get(
        "supplier_id",
        product.supplier_id
    )

    product.images = data.get(
        "images",
        product.images
    )

    product.specifications = data.get(
        "specifications",
        product.specifications
    )

    db.session.commit()

    return jsonify({
        "message": "Товар обновлен"
    }), 200


# =========================
# DELETE PRODUCT
# =========================
@products_bp.route(
    "/<int:product_id>",
    methods=["DELETE"]
)
@jwt_required()
def delete_product(product_id):

    product = Product.query.get_or_404(
        product_id
    )

    db.session.delete(product)

    db.session.commit()

    return jsonify({
        "message": "Товар удален"
    }), 200
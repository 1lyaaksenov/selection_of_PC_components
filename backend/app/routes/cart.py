from flask import Blueprint
from flask import jsonify
from flask import request

from flask_jwt_extended import (
    jwt_required,
    get_jwt_identity
)

from app.extensions import db

from app.models.cart import Cart
from app.models.cart import CartItem


cart_bp = Blueprint(
    "cart",
    __name__
)


@cart_bp.route("/", methods=["GET"])
@jwt_required()
def get_cart():

    user_id = get_jwt_identity()

    cart = Cart.query.filter_by(
        user_id=user_id
    ).first()

    if not cart:
        return jsonify([])

    result = []

    for item in cart.items:
        result.append({
            "id": item.id,
            "product_id": item.product.id,
            "quantity": item.quantity,

            "product": {
                "id": item.product.id,
                "name": item.product.name,
                "price": float(item.product.price),
                "images": item.product.images
            }
        })

    return jsonify(result)


@cart_bp.route("/add", methods=["POST"])
@jwt_required()
def add_to_cart():

    user_id = get_jwt_identity()

    data = request.json

    cart = Cart.query.filter_by(
        user_id=user_id
    ).first()

    if not cart:

        cart = Cart(
            user_id=user_id
        )

        db.session.add(cart)

        db.session.commit()

    item = CartItem.query.filter_by(
        cart_id=cart.id,
        product_id=data["product_id"]
    ).first()

    if item:
        item.quantity += 1

    else:
        item = CartItem(
            cart_id=cart.id,
            product_id=data["product_id"],
            quantity=1
        )

        db.session.add(item)

    db.session.commit()

    return jsonify({
        "message": "Added to cart"
    })

@cart_bp.route("/<int:item_id>", methods=["PUT"])
@jwt_required()
def update_cart_item(item_id):

    item = CartItem.query.get_or_404(item_id)

    data = request.get_json()

    quantity = data.get("quantity", 1)

    item.quantity = quantity

    db.session.commit()

    return jsonify({
        "message": "Количество обновлено"
    }), 200


# =========================
# DELETE CART ITEM
# =========================
@cart_bp.route("/<int:item_id>", methods=["DELETE"])
@jwt_required()
def delete_cart_item(item_id):

    item = CartItem.query.get_or_404(item_id)

    db.session.delete(item)

    db.session.commit()

    return jsonify({
        "message": "Товар удален из корзины"
    }), 200
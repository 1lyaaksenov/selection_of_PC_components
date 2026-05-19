from flask import Blueprint
from app.models import Cart

cart_bp = Blueprint("cart", __name__)


@cart_bp.route("/<int:user_id>")
def get_cart(user_id):
    cart = Cart.query.filter_by(user_id=user_id).first()

    if not cart:
        return {"items": []}

    return {
        "items": [
            {"product_id": i.product_id, "qty": i.quantity}
            for i in cart.items
        ]
    }
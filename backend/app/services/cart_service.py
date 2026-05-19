import json
from app.models.cart import Cart, CartItem
from app.extensions import db, redis_client


def get_cart(user_id):
    cache_key = f"cart:{user_id}"

    cached = redis_client.get(cache_key)
    if cached:
        return json.loads(cached)

    cart = Cart.query.filter_by(user_id=user_id).first()
    if not cart:
        return {"items": []}

    items = [
        {
            "product_id": i.product_id,
            "quantity": i.quantity
        }
        for i in cart.items
    ]

    data = {"items": items}

    redis_client.setex(cache_key, 30, json.dumps(data))
    return data


def add_to_cart(data):
    user_id = data["user_id"]
    product_id = data["product_id"]

    cart = Cart.query.filter_by(user_id=user_id).first()
    if not cart:
        cart = Cart(user_id=user_id)
        db.session.add(cart)
        db.session.commit()

    item = CartItem.query.filter_by(
        cart_id=cart.id,
        product_id=product_id
    ).first()

    if item:
        item.quantity += 1
    else:
        item = CartItem(cart_id=cart.id, product_id=product_id, quantity=1)
        db.session.add(item)

    db.session.commit()

    # инвалидируем кэш
    redis_client.delete(f"cart:{user_id}")
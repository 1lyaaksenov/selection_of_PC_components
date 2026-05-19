from app.models.order import Order, OrderItem
from app.models.cart import Cart
from app.extensions import db, redis_client
from app.models.product import Product


def create_order(data):
    user_id = data["user_id"]

    cart = Cart.query.filter_by(user_id=user_id).first()
    if not cart:
        return None

    order = Order(user_id=user_id)
    db.session.add(order)
    db.session.commit()

    for item in cart.items:
        product = Product.query.get(item.product_id)

        order_item = OrderItem(
            order_id=order.id,
            product_id=product.id,
            price_at_purchase=product.price,
            quantity=item.quantity
        )
        db.session.add(order_item)

    db.session.commit()

    # очистка корзины
    for item in cart.items:
        db.session.delete(item)

    db.session.commit()

    redis_client.delete(f"cart:{user_id}")

    return {"order_id": order.id}
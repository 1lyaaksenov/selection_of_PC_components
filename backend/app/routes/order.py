from flask import Blueprint
from flask import jsonify
from flask import request

from flask_jwt_extended import (
    jwt_required,
    get_jwt_identity
)

from app.extensions import db

from app.models.order import (
    Order,
    OrderItem
)

from app.models.product import Product
from app.models.user import User


orders_bp = Blueprint(
    "orders",
    __name__,
    url_prefix="/api/orders"
)


# =========================
# GET ALL ORDERS
# =========================
@orders_bp.route("/", methods=["GET"])
@jwt_required()
def get_orders():

    orders = Order.query.order_by(
        Order.created_at.desc()
    ).all()

    result = []

    for order in orders:

        result.append({

            "id": order.id,

            "status": order.status,

            "total_price": float(
                order.total_price
            ),

            "name": order.name,

            "phone": order.phone,

            "email": order.email,

            "address": order.address,

            "comment": order.comment,

            "created_at": (
                order.created_at.isoformat()
                if order.created_at
                else None
            ),

            "user": {
                "id": order.user.id,
                "email": order.user.email,
                "first_name": order.user.first_name,
                "last_name": order.user.last_name,
            },

            "items": [

                {
                    "id": item.id,

                    "quantity": item.quantity,

                    "price": float(
                        item.price_at_purchase
                    ),

                    "total": (
                        float(item.price_at_purchase)
                        * item.quantity
                    ),

                    "product": {
                        "id": item.product.id,

                        "name": item.product.name,

                        "price": float(
                            item.product.price
                        ),

                        "images": item.product.images,

                        "category": (
                            item.product.category.name
                            if item.product.category
                            else None
                        )
                    }
                }

                for item in order.items
            ]
        })

    return jsonify(result), 200


# =========================
# GET MY ORDERS
# =========================
@orders_bp.route("/my", methods=["GET"])
@jwt_required()
def get_my_orders():

    user_id = get_jwt_identity()

    orders = Order.query.filter_by(
        user_id=user_id
    ).order_by(
        Order.created_at.desc()
    ).all()

    result = []

    for order in orders:

        result.append({

            "id": order.id,

            "status": order.status,

            "total_price": float(
                order.total_price
            ),

            "name": order.name,

            "phone": order.phone,

            "email": order.email,

            "address": order.address,

            "comment": order.comment,

            "created_at": (
                order.created_at.isoformat()
                if order.created_at
                else None
            ),

            "items": [

                {
                    "id": item.id,

                    "quantity": item.quantity,

                    "price": float(
                        item.price_at_purchase
                    ),

                    "total": (
                        float(item.price_at_purchase)
                        * item.quantity
                    ),

                    "product": {
                        "id": item.product.id,

                        "name": item.product.name,

                        "price": float(
                            item.product.price
                        ),

                        "images": item.product.images,

                        "category": (
                            item.product.category.name
                            if item.product.category
                            else None
                        )
                    }
                }

                for item in order.items
            ]
        })

    return jsonify(result), 200


# =========================
# GET ONE ORDER
# =========================
@orders_bp.route(
    "/<int:order_id>",
    methods=["GET"]
)
@jwt_required()
def get_order(order_id):

    order = Order.query.get_or_404(
        order_id
    )

    result = {

        "id": order.id,

        "status": order.status,

        "total_price": float(
            order.total_price
        ),

        "name": order.name,

        "phone": order.phone,

        "email": order.email,

        "address": order.address,

        "comment": order.comment,

        "created_at": (
            order.created_at.isoformat()
            if order.created_at
            else None
        ),

        "items": [

            {
                "id": item.id,

                "quantity": item.quantity,

                "price": float(
                    item.price_at_purchase
                ),

                "total": (
                    float(item.price_at_purchase)
                    * item.quantity
                ),

                "product": {
                    "id": item.product.id,

                    "name": item.product.name,

                    "price": float(
                        item.product.price
                    ),

                    "images": item.product.images,

                    "description": (
                        item.product.description
                    )
                }
            }

            for item in order.items
        ]
    }

    return jsonify(result), 200


# =========================
# CREATE ORDER
# =========================
@orders_bp.route("/", methods=["POST"])
@jwt_required()
def create_order():

    user_id = get_jwt_identity()

    data = request.get_json()

    items = data.get("items", [])

    if not items:

        return jsonify({
            "message": "Корзина пуста"
        }), 400

    total_price = 0

    order_products = []

    for item in items:

        product_id = item.get(
            "product_id"
        )

        quantity = item.get(
            "quantity",
            1
        )

        product = Product.query.get(
            product_id
        )

        if not product:
            continue

        item_total = (
            float(product.price)
            * quantity
        )

        total_price += item_total

        order_products.append({
            "product": product,
            "quantity": quantity
        })

    if not order_products:

        return jsonify({
            "message": "Товары не найдены"
        }), 400

    order = Order(

        user_id=user_id,

        name=data.get("name"),

        phone=data.get("phone"),

        email=data.get("email"),

        address=data.get("address"),

        comment=data.get("comment"),

        total_price=total_price,

        status="pending"
    )

    db.session.add(order)

    db.session.flush()

    for item in order_products:

        order_item = OrderItem(

            order_id=order.id,

            product_id=item[
                "product"
            ].id,

            quantity=item[
                "quantity"
            ],

            price_at_purchase=item[
                "product"
            ].price
        )

        db.session.add(order_item)

    db.session.commit()

    return jsonify({

        "message":
            "Заказ успешно оформлен",

        "order_id":
            order.id

    }), 201


# =========================
# UPDATE ORDER STATUS
# =========================
@orders_bp.route(
    "/<int:order_id>",
    methods=["PUT"]
)
@jwt_required()
def update_order(order_id):

    order = Order.query.get_or_404(
        order_id
    )

    data = request.get_json()

    order.status = data.get(
        "status",
        order.status
    )

    db.session.commit()

    return jsonify({
        "message":
            "Статус заказа обновлен"
    }), 200


# =========================
# DELETE ORDER
# =========================
@orders_bp.route(
    "/<int:order_id>",
    methods=["DELETE"]
)
@jwt_required()
def delete_order(order_id):

    order = Order.query.get_or_404(
        order_id
    )

    db.session.delete(order)

    db.session.commit()

    return jsonify({
        "message":
            "Заказ удален"
    }), 200
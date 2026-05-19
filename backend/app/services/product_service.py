import json
from app.models.product import Product, ProductSpec
from app.extensions import db, redis_client


CACHE_TTL = 60  # секунд


def serialize_product(product):
    return {
        "id": product.id,
        "name": product.name,
        "price": float(product.price),
        "category_id": product.category_id,
        "specs": {spec.key: spec.value for spec in product.specs}
    }


def get_product(product_id):
    cache_key = f"product:{product_id}"

    cached = redis_client.get(cache_key)
    if cached:
        return json.loads(cached)

    product = Product.query.get(product_id)
    if not product:
        return None

    data = serialize_product(product)

    redis_client.setex(cache_key, CACHE_TTL, json.dumps(data))
    return data


def get_products(filters):
    query = Product.query

    if "category_id" in filters:
        query = query.filter_by(category_id=filters.get("category_id"))

    products = query.limit(50).all()

    return [serialize_product(p) for p in products]
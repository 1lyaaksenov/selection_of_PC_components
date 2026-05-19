from app.models.product import Product


def recommend_products(user_id):
    # MVP: топ дешевых товаров
    products = Product.query.order_by(Product.price.asc()).limit(5).all()

    return [
        {"id": p.id, "name": p.name, "price": float(p.price)}
        for p in products
    ]


def recommend_build(data):
    budget = data.get("budget", 1000)

    products = Product.query.order_by(Product.price.asc()).all()

    total = 0
    build = []

    for p in products:
        if total + float(p.price) <= budget:
            build.append(p.id)
            total += float(p.price)

    return {"build": build, "total": total}
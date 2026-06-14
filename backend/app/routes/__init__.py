from .auth import auth_bp
from .user import users_bp
from .categories import categories_bp
from .products import products_bp
from .cart import cart_bp
from .builds import builds_bp
from .order import orders_bp
from .uploads import uploads_bp
from .supliers import suppliers_bp


def register_routes(app):

    app.register_blueprint(
        auth_bp,
        url_prefix="/api/auth"
    )

    app.register_blueprint(
        users_bp,
        url_prefix="/api/users"
    )

    app.register_blueprint(
        categories_bp,
        url_prefix="/api/categories"
    )

    app.register_blueprint(
        products_bp,
        url_prefix="/api/products"
    )

    app.register_blueprint(
        cart_bp,
        url_prefix="/api/cart"
    )

    app.register_blueprint(
        builds_bp,
        url_prefix="/api/builds"
    )

    app.register_blueprint(
        orders_bp,
        url_prefix="/api/orders"
    )

    app.register_blueprint(
        uploads_bp
    )

    app.register_blueprint(
        suppliers_bp,
        url_prefix="/api/suppliers"
    )
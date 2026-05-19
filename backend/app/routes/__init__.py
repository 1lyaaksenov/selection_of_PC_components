from .auth import auth_bp
from .products import products_bp
from .cart import cart_bp
from .builds import builds_bp


def register_routes(app):
    app.register_blueprint(auth_bp, url_prefix="/api/auth")
    app.register_blueprint(products_bp, url_prefix="/api/products")
    app.register_blueprint(cart_bp, url_prefix="/api/cart")
    app.register_blueprint(builds_bp, url_prefix="/api/builds")
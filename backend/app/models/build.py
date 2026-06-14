from app.extensions import db


class Build(db.Model):
    __tablename__ = "builds"

    id = db.Column(db.Integer, primary_key=True)

    user_id = db.Column(
        db.Integer,
        db.ForeignKey("users.id", ondelete="CASCADE")
    )

    name = db.Column(db.String(255))

    created_at = db.Column(
        db.DateTime,
        server_default=db.func.now()
    )

class BuildItem(db.Model):
    __tablename__ = "build_items"

    id = db.Column(db.Integer, primary_key=True)

    build_id = db.Column(
        db.Integer,
        db.ForeignKey("builds.id")
    )

    product_id = db.Column(
        db.Integer,
        db.ForeignKey("products.id")
    )

    product = db.relationship("Product")
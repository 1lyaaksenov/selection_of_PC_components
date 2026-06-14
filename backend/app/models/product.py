from app.extensions import db
from sqlalchemy.dialects.postgresql import JSONB


class Product(db.Model):
    __tablename__ = "products"

    id = db.Column(
        db.Integer,
        primary_key=True
    )

    name = db.Column(
        db.String(255),
        nullable=False
    )

    description = db.Column(
        db.Text
    )

    price = db.Column(
        db.Numeric(10, 2),
        nullable=False
    )

    specifications = db.Column(
        JSONB,
        nullable=True,
        default=dict
    )

    images = db.Column(
        JSONB,
        nullable=True,
        default=list
    )

    category_id = db.Column(
        db.Integer,
        db.ForeignKey("categories.id")
    )

    supplier_id = db.Column(
        db.Integer,
        db.ForeignKey("suppliers.id")
    )

    created_at = db.Column(
        db.DateTime,
        server_default=db.func.now()
    )

    category = db.relationship(
        "Category",
        backref="products"
    )

    supplier = db.relationship(
        "Supplier",
        backref="products"
    )
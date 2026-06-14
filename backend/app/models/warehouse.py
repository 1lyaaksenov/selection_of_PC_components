from app.extensions import db


class Warehouse(db.Model):
    __tablename__ = "warehouses"

    id = db.Column(
        db.Integer,
        primary_key=True
    )

    name = db.Column(
        db.String(255),
        nullable=False
    )
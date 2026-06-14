from flask import Blueprint, jsonify

from app.models.supplier import Supplier

suppliers_bp = Blueprint(
    "suppliers",
    __name__
)

@suppliers_bp.route("/", methods=["GET"])
def get_suppliers():

    suppliers = Supplier.query.all()

    result = []

    for supplier in suppliers:

        result.append({
            "id": supplier.id,
            "name": supplier.name
        })

    return jsonify(result), 200
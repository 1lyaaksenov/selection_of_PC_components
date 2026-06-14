from flask import Blueprint, request, jsonify
from flask_jwt_extended import jwt_required, get_jwt_identity

from app.extensions import db
from app.models.user import User
from app.models.role import Role

users_bp = Blueprint("users", __name__)

@users_bp.route("/", methods=["GET"])
@jwt_required()
def get_other_users():
    current_user_id = get_jwt_identity()

    users = User.query.filter(User.id != current_user_id).all()

    result = []
    for user in users:
        result.append({
            "id": user.id,
            "first_name": user.first_name,
            "last_name": user.last_name,
            "middle_name": user.middle_name,
            "email": user.email,
            "birth_date": user.birth_date.isoformat() if user.birth_date else None,
            "role": user.role.name if user.role else None,
            "created_at": user.created_at.isoformat() if user.created_at else None
        })

    return jsonify(result), 200

@users_bp.route("/me", methods=["GET"])
@jwt_required()
def get_me():
    user_id = get_jwt_identity()

    user = User.query.get_or_404(user_id)

    return jsonify({
        "id": user.id,
        "first_name": user.first_name,
        "last_name": user.last_name,
        "middle_name": user.middle_name,
        "email": user.email,
        "birth_date": user.birth_date
    })

@users_bp.route("/me", methods=["PATCH"])
@jwt_required()
def update_me():
    user_id = get_jwt_identity()

    user = User.query.get_or_404(user_id)

    data = request.json

    user.first_name = data.get(
        "first_name",
        user.first_name
    )

    user.last_name = data.get(
        "last_name",
        user.last_name
    )

    user.middle_name = data.get(
        "middle_name",
        user.middle_name
    )

    user.birth_date = data.get(
        "birth_date",
        user.birth_date
    )

    db.session.commit()

    return jsonify({"message": "updated"})

@users_bp.route("/me", methods=["DELETE"])
@jwt_required()
def delete_me():
    user_id = get_jwt_identity()

    user = User.query.get_or_404(user_id)

    db.session.delete(user)
    db.session.commit()

    return jsonify({
        "message": "account deleted"
    })

# =========================
# UPDATE USER ROLE
# =========================
@users_bp.route("/<int:user_id>/role", methods=["PUT"])
@jwt_required()
def update_user_role(user_id):

    current_user_id = get_jwt_identity()

    current_user = User.query.get_or_404(
        current_user_id
    )

    # Проверка на администратора
    if not current_user.role or current_user.role.name != "admin":

        return jsonify({
            "message": "Нет доступа"
        }), 403

    user = User.query.get_or_404(user_id)

    data = request.get_json()

    role_name = data.get("role")

    if not role_name:

        return jsonify({
            "message": "Роль не указана"
        }), 400

    role = Role.query.filter_by(
        name=role_name
    ).first()

    if not role:

        return jsonify({
            "message": "Роль не найдена"
        }), 404

    user.role_id = role.id

    db.session.commit()

    return jsonify({
        "message": "Роль обновлена"
    }), 200
from flask import Blueprint, request, jsonify

from flask_jwt_extended import (
    create_access_token,
    create_refresh_token
)

from werkzeug.security import (
    generate_password_hash,
    check_password_hash
)

from app.extensions import db
from app.models.user import User
from app.models.role import Role


auth_bp = Blueprint(
    "auth",
    __name__
)


# ====================================
# REGISTER
# ====================================
@auth_bp.route("/register", methods=["POST"])
def register():

    data = request.get_json()

    if not data:
        return jsonify({
            "error": "Нет данных"
        }), 400

    existing_user = User.query.filter_by(
        email=data.get("email")
    ).first()

    if existing_user:
        return jsonify({
            "error": "Email уже существует"
        }), 409

    role = Role.query.filter_by(
        name="user"
    ).first()

    if not role:
        role = Role(name="user")

        db.session.add(role)
        db.session.commit()

    user = User(
        first_name=data.get("first_name"),
        last_name=data.get("last_name"),
        middle_name=data.get("middle_name"),
        email=data.get("email"),

        password_hash=generate_password_hash(
            data.get("password")
        ),

        birth_date=data.get("birth_date"),

        role_id=role.id
    )

    db.session.add(user)

    db.session.commit()

    access_token = create_access_token(
        identity=str(user.id)
    )

    refresh_token = create_refresh_token(
        identity=str(user.id)
    )

    return jsonify({

        "message": "Пользователь создан",

        "access_token": access_token,
        "refresh_token": refresh_token,

        "user": {
            "id": user.id,
            "email": user.email,
            "first_name": user.first_name,
            "last_name": user.last_name,
        }

    }), 201


# ====================================
# LOGIN
# ====================================
@auth_bp.route("/login", methods=["POST"])
def login():

    data = request.get_json()


    if not data:
        return jsonify({
            "error": "Нет данных"
        }), 400

    email = data.get("email")
    password = data.get("password")

    user = User.query.filter_by(
        email=email
    ).first()

    if not user:
        return jsonify({
            "error": "Пользователь не найден"
        }), 404

    if not check_password_hash(
        user.password_hash,
        password
    ):
        return jsonify({
            "error": "Неверный пароль"
        }), 401

    access_token = create_access_token(
        identity=str(user.id)
    )

    refresh_token = create_refresh_token(
        identity=str(user.id)
    )


    return jsonify({

        "access_token": access_token,
        "refresh_token": refresh_token,

        "user": {
            "id": user.id,
            "email": user.email,
            "first_name": user.first_name,
            "last_name": user.last_name,
        }

    }), 200
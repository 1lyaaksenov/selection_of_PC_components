from flask import Blueprint, request, jsonify
from app.models.user import User
from app.extensions import db

from flask_jwt_extended import (
    create_access_token,
    create_refresh_token,
    jwt_required,
    get_jwt_identity
)

import bcrypt

auth_bp = Blueprint("auth", __name__)


# =========================
# REGISTER
# =========================
@auth_bp.route("/register", methods=["POST"])
def register():
    data = request.json

    if User.query.filter_by(email=data["email"]).first():
        return jsonify({"error": "User exists"}), 400

    hashed = bcrypt.hashpw(
        data["password"].encode(),
        bcrypt.gensalt()
    ).decode()

    user = User(
        email=data["email"],
        password=hashed,
        role_id=1
    )

    db.session.add(user)
    db.session.commit()

    access = create_access_token(identity=user.id)
    refresh = create_refresh_token(identity=user.id)

    return jsonify({
        "access_token": access,
        "refresh_token": refresh
    })


# =========================
# LOGIN
# =========================
@auth_bp.route("/login", methods=["POST"])
def login():
    data = request.json

    user = User.query.filter_by(email=data["email"]).first()

    if not user:
        return jsonify({"error": "User not found"}), 404

    if not bcrypt.checkpw(
        data["password"].encode(),
        user.password.encode()
    ):
        return jsonify({"error": "Wrong password"}), 401

    access = create_access_token(identity=user.id)
    refresh = create_refresh_token(identity=user.id)

    return jsonify({
        "access_token": access,
        "refresh_token": refresh
    })


# =========================
# REFRESH TOKEN
# =========================
@auth_bp.route("/refresh", methods=["POST"])
@jwt_required(refresh=True)
def refresh():
    user_id = get_jwt_identity()

    new_access = create_access_token(identity=user_id)

    return jsonify({
        "access_token": new_access
    })


# =========================
# PROTECTED ROUTE
# =========================
@auth_bp.route("/me")
@jwt_required()
def me():
    user_id = get_jwt_identity()
    user = User.query.get(user_id)

    return jsonify({
        "id": user.id,
        "email": user.email,
        "role_id": user.role_id
    })
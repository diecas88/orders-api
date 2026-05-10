from flask import Blueprint, request, jsonify
from app.services.auth.auth_service import register_user, authenticate_user

auth_bp = Blueprint("auth", __name__)


@auth_bp.route("/register", methods=["POST"])
def register():
    data = request.json

    user = register_user(data["name"],data["lastname"],data["username"],data["email"],data["password"],data["role"])

    return jsonify({"message": "usuario creado", "id": user.id})


@auth_bp.route("/login", methods=["POST"])
def login():
    data = request.json

    token = authenticate_user(data["email"], data["password"])

    if not token:
        return jsonify({"error": "Credenciales no validas"}), 401

    return jsonify({"token": token})

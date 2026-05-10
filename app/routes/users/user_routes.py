from flask import Blueprint, jsonify
from flask_jwt_extended import jwt_required, get_jwt, get_jwt_identity
from app.utils.decorators import role_required

user_bp = Blueprint("users", __name__)


@user_bp.route("/me")
@jwt_required()
def profile():
    user_id = get_jwt_identity()
    claims = get_jwt()

    return jsonify({
        "user_id": user_id,
        "role": claims["role"],
        "username": claims["username"],
        "message" : f'Bienvenido usuario {claims["username"]}'
    })

@user_bp.route("/admin")
@jwt_required()
@role_required("admin")
def admin_only():
    return jsonify({"message": "Welcome admin"})

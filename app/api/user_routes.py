from flask import Blueprint, request, jsonify

from app.services.user_service import UserService

user_bp = Blueprint("users", __name__)


@user_bp.route("/users", methods=["POST"])
def create_user():

    data = request.get_json()

    try:

        user = UserService.create_user(
            name=data["name"],
            email=data["email"]
        )

        return jsonify({
            "message": "User created successfully.",
            "user_id": user.id
        }), 201

    except Exception as e:

        return jsonify({
            "error": str(e)
        }), 400


@user_bp.route("/users/<int:user_id>", methods=["GET"])
def get_user(user_id):

    user = UserService.get_user(user_id)

    if not user:

        return jsonify({
            "error": "User not found."
        }), 404

    return jsonify({
        "id": user.id,
        "name": user.name,
        "email": user.email,
        "withdrawable_balance": user.withdrawable_balance
    })


@user_bp.route("/users", methods=["GET"])
def get_all_users():

    users = UserService.get_all_users()

    result = []

    for user in users:

        result.append({
            "id": user.id,
            "name": user.name,
            "email": user.email,
            "withdrawable_balance": user.withdrawable_balance
        })

    return jsonify(result)
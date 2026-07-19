from flask import Blueprint, request, jsonify

from app.services.withdrawal_service import WithdrawalService

withdrawal_bp = Blueprint("withdrawals", __name__)


@withdrawal_bp.route("/withdraw", methods=["POST"])
def withdraw():

    data = request.get_json()

    try:

        result = WithdrawalService.withdraw(
            user_id=data["user_id"],
            amount=data["amount"]
        )

        return jsonify(result)

    except Exception as e:

        return jsonify({
            "error": str(e)
        }), 400
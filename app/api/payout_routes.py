from flask import Blueprint, jsonify

from app.services.advance_payout_service import AdvancePayoutService

payout_bp = Blueprint("payouts", __name__)


@payout_bp.route("/payouts/advance", methods=["POST"])
def process_advance_payout():

    result = AdvancePayoutService.process()

    return jsonify(result)
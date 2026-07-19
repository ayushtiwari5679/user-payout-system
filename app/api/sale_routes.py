from flask import Blueprint, request, jsonify

from app.services.sale_service import SaleService
from app.services.reconciliation_service import ReconciliationService
from app.models.sale import SaleStatus

sale_bp = Blueprint("sales", __name__)


@sale_bp.route("/sales", methods=["POST"])
def create_sale():

    data = request.get_json()

    try:

        sale = SaleService.create_sale(
            user_id=data["user_id"],
            brand=data["brand"],
            earning=data["earning"]
        )

        return jsonify({
            "message": "Sale created successfully.",
            "sale_id": sale.id
        }), 201

    except Exception as e:

        return jsonify({
            "error": str(e)
        }), 400


@sale_bp.route("/sales/<int:sale_id>/approve", methods=["PUT"])
def approve_sale(sale_id):

    try:

        ReconciliationService.reconcile_sale(
            sale_id,
            SaleStatus.APPROVED
        )

        return jsonify({
            "message": "Sale approved successfully."
        })

    except Exception as e:

        return jsonify({
            "error": str(e)
        }), 400


@sale_bp.route("/sales/<int:sale_id>/reject", methods=["PUT"])
def reject_sale(sale_id):

    try:

        ReconciliationService.reconcile_sale(
            sale_id,
            SaleStatus.REJECTED
        )

        return jsonify({
            "message": "Sale rejected successfully."
        })

    except Exception as e:

        return jsonify({
            "error": str(e)
        }), 400
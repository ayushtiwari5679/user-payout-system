from app.database.db import db

from app.models.sale import SaleStatus

from app.models.payout import (
    Payout,
    PayoutType,
    PayoutStatus
)

from app.repositories.sale_repository import SaleRepository
from app.repositories.user_repository import UserRepository
from app.repositories.payout_repository import PayoutRepository


class ReconciliationService:

    @staticmethod
    def reconcile_sale(sale_id, new_status):

        sale = SaleRepository.get_by_id(sale_id)

        if not sale:
            raise Exception("Sale not found")

        if sale.status != SaleStatus.PENDING:
            raise Exception("Sale already reconciled.")

        user = UserRepository.get_by_id(sale.user_id)

        try:

            # -----------------------
            # APPROVED SALE
            # -----------------------
            if new_status == SaleStatus.APPROVED:

                remaining_amount = sale.earning - sale.advance_amount

                payout = Payout(
                    user_id=user.id,
                    sale_id=sale.id,
                    amount=remaining_amount,
                    payout_type=PayoutType.FINAL,
                    status=PayoutStatus.SUCCESS
                )

                PayoutRepository.create(payout)

                user.withdrawable_balance += remaining_amount

                sale.status = SaleStatus.APPROVED

            # -----------------------
            # REJECTED SALE
            # -----------------------
            elif new_status == SaleStatus.REJECTED:

                adjustment = sale.advance_amount

                user.withdrawable_balance -= adjustment

                sale.status = SaleStatus.REJECTED

            else:
                raise Exception("Invalid Sale Status")

            SaleRepository.update()
            UserRepository.update()

            db.session.commit()

            return {
                "message": "Reconciliation completed successfully."
            }

        except Exception as e:

            db.session.rollback()

            raise e
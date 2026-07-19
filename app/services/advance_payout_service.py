from app.models.payout import (
    Payout,
    PayoutType,
    PayoutStatus
)

from app.repositories.sale_repository import SaleRepository
from app.repositories.user_repository import UserRepository
from app.repositories.payout_repository import PayoutRepository

from app.services.payment_gateway import PaymentGateway


class AdvancePayoutService:

    @staticmethod
    def process():

        pending_sales = SaleRepository.get_pending_sales()

        if not pending_sales:
            return {
                "message": "No pending sales found."
            }

        success_count = 0
        failed_count = 0

        for sale in pending_sales:

            advance_amount = sale.earning * 0.10

            user = UserRepository.get_by_id(sale.user_id)

            success = PaymentGateway.transfer(advance_amount)

            # -------------------------
            # PAYMENT SUCCESS
            # -------------------------

            if success:

                payout = Payout(
                    user_id=user.id,
                    sale_id=sale.id,
                    amount=advance_amount,
                    payout_type=PayoutType.ADVANCE,
                    status=PayoutStatus.SUCCESS
                )

                PayoutRepository.create(payout)

                sale.advance_paid = True
                sale.advance_amount = advance_amount

                user.withdrawable_balance += advance_amount

                SaleRepository.update()
                UserRepository.update()

                success_count += 1

            # -------------------------
            # PAYMENT FAILED
            # -------------------------

            else:

                payout = Payout(
                    user_id=user.id,
                    sale_id=sale.id,
                    amount=advance_amount,
                    payout_type=PayoutType.ADVANCE,
                    status=PayoutStatus.FAILED
                )

                PayoutRepository.create(payout)

                failed_count += 1

        return {
            "message": "Advance payout processing completed.",
            "successful_payouts": success_count,
            "failed_payouts": failed_count
        }
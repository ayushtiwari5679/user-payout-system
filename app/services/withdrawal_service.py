from datetime import datetime, timedelta

from app.models.withdrawal import (
    Withdrawal,
    WithdrawalStatus
)

from app.repositories.user_repository import UserRepository
from app.repositories.withdrawal_repository import WithdrawalRepository

from app.services.payment_gateway import PaymentGateway


class WithdrawalService:

    @staticmethod
    def withdraw(user_id, amount):

        user = UserRepository.get_by_id(user_id)

        if not user:
            raise Exception("User not found.")

        # -----------------------
        # CHECK BALANCE
        # -----------------------
        if amount > user.withdrawable_balance:
            raise Exception("Insufficient balance.")

        # -----------------------
        # 24-HOUR RULE
        # -----------------------
        if user.last_withdrawal:

            time_difference = datetime.utcnow() - user.last_withdrawal

            if time_difference < timedelta(hours=24):
                raise Exception(
                    "Only one withdrawal is allowed every 24 hours."
                )

        # -----------------------
        # CALL PAYMENT GATEWAY
        # -----------------------
        success = PaymentGateway.transfer(amount)

        if success:

            withdrawal = Withdrawal(
                user_id=user.id,
                amount=amount,
                status=WithdrawalStatus.COMPLETED
            )

            WithdrawalRepository.create(withdrawal)

            user.withdrawable_balance -= amount

            user.last_withdrawal = datetime.utcnow()

            UserRepository.update()

            return {
                "status": "SUCCESS",
                "message": "Withdrawal completed successfully."
            }

        else:

            withdrawal = Withdrawal(
                user_id=user.id,
                amount=amount,
                status=WithdrawalStatus.FAILED
            )

            WithdrawalRepository.create(withdrawal)

            return {
                "status": "FAILED",
                "message": "Withdrawal failed. Please retry."
            }
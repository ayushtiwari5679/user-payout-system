from app.database.db import db
from app.models.withdrawal import Withdrawal


class WithdrawalRepository:

    @staticmethod
    def create(withdrawal):
        db.session.add(withdrawal)
        db.session.commit()
        return withdrawal

    @staticmethod
    def get_by_id(withdrawal_id):
        return Withdrawal.query.get(withdrawal_id)

    @staticmethod
    def update():
        db.session.commit()

    @staticmethod
    def get_all():
        return Withdrawal.query.all()
from app.database.db import db
from app.models.payout import Payout


class PayoutRepository:

    @staticmethod
    def create(payout):
        db.session.add(payout)
        db.session.commit()
        return payout

    @staticmethod
    def get_by_id(payout_id):
        return Payout.query.get(payout_id)

    @staticmethod
    def update():
        db.session.commit()

    @staticmethod
    def get_all():
        return Payout.query.all()
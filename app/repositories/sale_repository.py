from app.database.db import db
from app.models.sale import Sale, SaleStatus


class SaleRepository:

    @staticmethod
    def create(sale):
        db.session.add(sale)
        db.session.commit()
        return sale

    @staticmethod
    def get_by_id(sale_id):
        return Sale.query.get(sale_id)

    @staticmethod
    def get_pending_sales():
        return Sale.query.filter_by(
            status=SaleStatus.PENDING,
            advance_paid=False
        ).all()

    @staticmethod
    def update():
        db.session.commit()

    @staticmethod
    def get_all():
        return Sale.query.all()
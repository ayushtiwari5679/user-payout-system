from app.models.sale import Sale
from app.repositories.sale_repository import SaleRepository


class SaleService:

    @staticmethod
    def create_sale(user_id, brand, earning):

        sale = Sale(
            user_id=user_id,
            brand=brand,
            earning=earning
        )

        return SaleRepository.create(sale)

    @staticmethod
    def get_sale(sale_id):

        return SaleRepository.get_by_id(sale_id)

    @staticmethod
    def get_all_sales():

        return SaleRepository.get_all()
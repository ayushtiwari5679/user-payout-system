import random


class PaymentGateway:

    @staticmethod
    def transfer(amount):
        """
        Simulate a payment gateway.

        Returns:
            True  -> Payment Successful (80%)
            False -> Payment Failed (20%)
        """

        if random.randint(1, 10) <= 8:
            return True

        return False
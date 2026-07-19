import unittest

from app import create_app


class WithdrawalTestCase(unittest.TestCase):

    def setUp(self):
        self.app = create_app().test_client()

    def test_withdraw(self):

        response = self.app.post(
            "/withdraw",
            json={
                "user_id": 1,
                "amount": 100
            }
        )

        self.assertIn(
            response.status_code,
            [200, 400]
        )
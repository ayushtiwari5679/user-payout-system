import unittest

from app import create_app


class PayoutTestCase(unittest.TestCase):

    def setUp(self):
        self.app = create_app().test_client()

    def test_advance_payout(self):

        response = self.app.post(
            "/payouts/advance"
        )

        self.assertEqual(
            response.status_code,
            200
        )
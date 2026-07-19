import unittest

from app import create_app


class SaleTestCase(unittest.TestCase):

    def setUp(self):
        self.app = create_app().test_client()

    def test_create_sale(self):

        response = self.app.post(
            "/sales",
            json={
                "user_id": 1,
                "brand": "Amazon",
                "earning": 1000
            }
        )

        self.assertEqual(response.status_code, 201)
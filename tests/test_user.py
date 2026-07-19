import unittest

from app import create_app


class UserTestCase(unittest.TestCase):

    def setUp(self):
        self.app = create_app().test_client()

    def test_home_api(self):

        response = self.app.get("/")

        self.assertEqual(response.status_code, 200)

    def test_create_user(self):

        response = self.app.post(
            "/users",
            json={
                "name": "Ayush",
                "email": "ayush@test.com"
            }
        )

        self.assertEqual(response.status_code, 201)
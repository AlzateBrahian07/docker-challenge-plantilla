import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from app import app


class TestApplication(unittest.TestCase):

    def setUp(self):
        app.config["TESTING"] = True
        self.client = app.test_client()

    def test_home_returns_200(self):
        response = self.client.get("/")
        self.assertEqual(response.status_code, 200)

    def test_home_contains_title(self):
        response = self.client.get("/")
        self.assertIn(b"Lista de tareas", response.data)

    def test_health_route_exists(self):
        response = self.client.get("/health")
        self.assertIn(response.status_code, [200, 503])


if __name__ == "__main__":
    unittest.main()

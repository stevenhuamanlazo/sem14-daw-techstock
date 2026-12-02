from unittest.mock import patch

from django.db import DatabaseError
from django.test import TestCase


class HealthTests(TestCase):
    def test_health_ok(self):
        self.assertEqual(self.client.get("/health/").status_code, 200)

    def test_health_without_database(self):
        with patch("api.health.connection") as connection:
            connection.cursor.side_effect = DatabaseError
            response = self.client.get("/health/")
        self.assertEqual(response.status_code, 503)

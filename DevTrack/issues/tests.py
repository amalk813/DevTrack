import json
import os
import tempfile
from unittest.mock import patch

from django.test import TestCase
from rest_framework.test import APIClient


class ReporterCreationTests(TestCase):
    def setUp(self):
        self.client = APIClient()

    def test_duplicate_reporter_id_returns_validation_error(self):
        with tempfile.NamedTemporaryFile("w", delete=False, suffix=".json") as temp_file:
            json.dump([
                {"id": 1, "name": "Existing Reporter", "email": "existing@example.com", "team": "Platform"}
            ], temp_file)
            temp_path = temp_file.name

        try:
            with patch("issues.views.REPORTER_FILE", temp_path):
                response = self.client.post(
                    "/api/reporter/",
                    {
                        "id": 1,
                        "name": "New Reporter",
                        "email": "new@example.com",
                        "team": "Engineering",
                    },
                    format="json",
                )

            self.assertEqual(response.status_code, 400)
            self.assertIn("reporter id already in use", response.json()["error"].lower())
        finally:
            if os.path.exists(temp_path):
                os.remove(temp_path)

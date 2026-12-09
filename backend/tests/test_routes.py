import os
import sys
import unittest
from pathlib import Path
from unittest.mock import AsyncMock, patch

# Ensure backend/ is on sys.path and no .env is required
BACKEND_DIR = Path(__file__).resolve().parent.parent
if str(BACKEND_DIR) not in sys.path:
    sys.path.insert(0, str(BACKEND_DIR))

os.environ.setdefault("DEBUG", "false")
os.environ.setdefault("GEMINI_API_KEY", "test-key-not-used")

from fastapi.testclient import TestClient
from main import app


class TestRoutes(unittest.TestCase):
    def setUp(self):
        self.init_db_patch = patch("main.init_db", new_callable=AsyncMock)
        self.init_db_patch.start()
        self.client = TestClient(app)

    def tearDown(self):
        self.init_db_patch.stop()

    def test_root_endpoint(self):
        response = self.client.get("/")
        self.assertEqual(response.status_code, 200)
        data = response.json()
        self.assertIsInstance(data, dict)

    def test_languages_endpoint(self):
        response = self.client.get("/languages")
        self.assertEqual(response.status_code, 200)
        data = response.json()
        self.assertTrue(isinstance(data, (list, dict)))

    @patch("api.routes.get_available_voices", new_callable=AsyncMock)
    def test_voices_endpoint(self, mock_voices):
        mock_voices.return_value = [{"id": "en_US-lessac-medium", "language": "en"}]
        response = self.client.get("/voices")
        self.assertEqual(response.status_code, 200)
        data = response.json()
        self.assertIsInstance(data, (list, dict))

    def test_upload_invalid_file_type(self):
        response = self.client.post(
            "/upload",
            files={"file": ("malicious.exe", b"not-a-media-file", "application/octet-stream")},
        )
        self.assertIn(response.status_code, (400, 415, 422))

    @patch("api.routes.get_job", new_callable=AsyncMock, return_value=None)
    def test_progress_unknown_job_id(self, _mock_get_job):
        response = self.client.get("/progress/nonexistent-job-id")
        self.assertEqual(response.status_code, 404)

    @patch("api.routes.get_job", new_callable=AsyncMock, return_value=None)
    def test_subtitles_unknown_job_id(self, _mock_get_job):
        response = self.client.get("/subtitles/nonexistent-job-id")
        self.assertEqual(response.status_code, 404)

    @patch("api.routes.get_job", new_callable=AsyncMock, return_value=None)
    def test_download_unknown_job_id(self, _mock_get_job):
        response = self.client.get("/download/nonexistent-job-id")
        self.assertEqual(response.status_code, 404)


if __name__ == "__main__":
    unittest.main()

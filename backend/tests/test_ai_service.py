import json
import os
import sys
import tempfile
import unittest
from pathlib import Path
from unittest.mock import MagicMock, patch

BACKEND_DIR = Path(__file__).resolve().parent.parent
if str(BACKEND_DIR) not in sys.path:
    sys.path.insert(0, str(BACKEND_DIR))

os.environ.setdefault("GEMINI_API_KEY", "test-key-not-used")

from services.ai_service import transcribe_and_translate_audio


class TestAIService(unittest.IsolatedAsyncioTestCase):
    def setUp(self):
        self.tmp_dir = tempfile.TemporaryDirectory()
        self.audio_path = Path(self.tmp_dir.name) / "sample.wav"
        self.audio_path.write_bytes(b"RIFF....WAVEfmt ")

    def tearDown(self):
        self.tmp_dir.cleanup()

    @patch("services.ai_service.genai.Client")
    async def test_transcribe_and_translate_success(self, mock_client_cls):
        mock_client = MagicMock()
        mock_client_cls.return_value = mock_client
        mock_client.files.upload.return_value = MagicMock(name="uploaded-file")
        mock_response = MagicMock()
        mock_response.text = json.dumps({
            "language": "en",
            "segments": [
                {"start": 0.0, "end": 2.0, "text": "Hello", "translated": "Hola"}
            ],
        })
        mock_client.models.generate_content.return_value = mock_response

        result = await transcribe_and_translate_audio(self.audio_path, target_language="es")
        self.assertEqual(result["language"], "en")
        self.assertEqual(len(result["segments"]), 1)
        self.assertEqual(result["segments"][0]["translated_text"], "Hola")

    @patch("services.ai_service.genai.Client")
    async def test_transcribe_and_translate_malformed_json(self, mock_client_cls):
        mock_client = MagicMock()
        mock_client_cls.return_value = mock_client
        mock_client.files.upload.return_value = MagicMock(name="uploaded-file")
        mock_response = MagicMock()
        mock_response.text = "{not valid json"
        mock_client.models.generate_content.return_value = mock_response

        with self.assertRaises(Exception):
            await transcribe_and_translate_audio(self.audio_path, target_language="es")

    @patch("services.ai_service.genai.Client")
    async def test_transcribe_and_translate_empty_response(self, mock_client_cls):
        mock_client = MagicMock()
        mock_client_cls.return_value = mock_client
        mock_client.files.upload.return_value = MagicMock(name="uploaded-file")
        mock_response = MagicMock()
        mock_response.text = ""
        mock_client.models.generate_content.return_value = mock_response

        with self.assertRaises(Exception):
            await transcribe_and_translate_audio(self.audio_path, target_language="es")

    @patch("services.ai_service.genai.Client")
    async def test_transcribe_and_translate_api_failure(self, mock_client_cls):
        mock_client = MagicMock()
        mock_client_cls.return_value = mock_client
        mock_client.files.upload.side_effect = RuntimeError("Gemini API unavailable")

        with self.assertRaises(RuntimeError):
            await transcribe_and_translate_audio(self.audio_path, target_language="es")


if __name__ == "__main__":
    unittest.main()

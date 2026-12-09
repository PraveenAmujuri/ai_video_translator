import sys
import tempfile
import unittest
from pathlib import Path
from unittest.mock import AsyncMock, patch

BACKEND_DIR = Path(__file__).resolve().parent.parent
if str(BACKEND_DIR) not in sys.path:
    sys.path.insert(0, str(BACKEND_DIR))

from services.media_service import extract_video_id, get_media_duration, has_video_stream


class TestMediaService(unittest.IsolatedAsyncioTestCase):
    def setUp(self):
        self.tmp_dir = tempfile.TemporaryDirectory()
        self.dummy_file = Path(self.tmp_dir.name) / "video.mp4"
        self.dummy_file.write_bytes(b"fake-mp4-bytes")

    def tearDown(self):
        self.tmp_dir.cleanup()

    def test_extract_video_id_valid_urls(self):
        self.assertEqual(extract_video_id("https://www.youtube.com/watch?v=dQw4w9WgXcQ"), "dQw4w9WgXcQ")
        self.assertEqual(extract_video_id("https://youtu.be/dQw4w9WgXcQ"), "dQw4w9WgXcQ")

    def test_extract_video_id_invalid_url(self):
        result = extract_video_id("not-a-valid-url")
        self.assertIsInstance(result, str)

    @patch("services.media_service.run_subprocess", new_callable=AsyncMock)
    async def test_has_video_stream_true(self, mock_run):
        mock_run.return_value = (0, "video\n", "")
        self.assertTrue(await has_video_stream(self.dummy_file))

    @patch("services.media_service.run_subprocess", new_callable=AsyncMock)
    async def test_has_video_stream_ffprobe_failure(self, mock_run):
        mock_run.return_value = (1, "", "ffprobe error")
        self.assertFalse(await has_video_stream(self.dummy_file))

    @patch("services.media_service.run_subprocess", new_callable=AsyncMock)
    async def test_get_media_duration_valid(self, mock_run):
        mock_run.return_value = (0, "12.345\n", "")
        duration = await get_media_duration(self.dummy_file)
        self.assertAlmostEqual(duration, 12.345, places=3)

    @patch("services.media_service.run_subprocess", new_callable=AsyncMock)
    async def test_get_media_duration_ffprobe_failure(self, mock_run):
        mock_run.return_value = (1, "", "ffprobe failed")
        duration = await get_media_duration(self.dummy_file)
        self.assertEqual(duration, 0.0)


if __name__ == "__main__":
    unittest.main()

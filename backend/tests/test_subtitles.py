import sys
import tempfile
import unittest
from pathlib import Path

BACKEND_DIR = Path(__file__).resolve().parent.parent
if str(BACKEND_DIR) not in sys.path:
    sys.path.insert(0, str(BACKEND_DIR))

from services.subtitle_service import generate_srt, generate_vtt, parse_srt


class TestSubtitleService(unittest.TestCase):
    def setUp(self):
        self.tmp_dir = tempfile.TemporaryDirectory()
        self.tmp_path = Path(self.tmp_dir.name)
        self.sample_segments = [
            {
                "start": 0.0,
                "end": 2.5,
                "text": "Hello world",
                "translated": "Hola mundo",
            },
            {
                "start": 3.0,
                "end": 5.25,
                "text": "Welcome to EchoX",
                "translated": "Bienvenido a EchoX",
            },
        ]

    def tearDown(self):
        self.tmp_dir.cleanup()

    def test_generate_srt_translated(self):
        out_path = self.tmp_path / "subtitles.srt"
        result = generate_srt(self.sample_segments, out_path, use_translated=True)
        self.assertTrue(result.exists())
        content = result.read_text(encoding="utf-8")
        self.assertIn("Hola mundo", content)
        self.assertIn("Bienvenido a EchoX", content)
        self.assertIn("00:00:00,000 --> 00:00:02,500", content)

    def test_generate_vtt_translated(self):
        out_path = self.tmp_path / "subtitles.vtt"
        result = generate_vtt(self.sample_segments, out_path, use_translated=True)
        self.assertTrue(result.exists())
        content = result.read_text(encoding="utf-8")
        self.assertTrue(content.startswith("WEBVTT"))
        self.assertIn("Hola mundo", content)
        self.assertIn("00:00:00.000 --> 00:00:02.500", content)

    def test_empty_subtitle_input(self):
        srt_path = self.tmp_path / "empty.srt"
        vtt_path = self.tmp_path / "empty.vtt"
        generate_srt([], srt_path)
        generate_vtt([], vtt_path)
        self.assertEqual(srt_path.read_text(encoding="utf-8").strip(), "")
        self.assertTrue(vtt_path.read_text(encoding="utf-8").startswith("WEBVTT"))

    def test_parse_srt_malformed_input(self):
        malformed = "not a valid srt block\n\n2\ninvalid-timestamp\nText"
        parsed = parse_srt(malformed)
        self.assertIsInstance(parsed, list)


if __name__ == "__main__":
    unittest.main()

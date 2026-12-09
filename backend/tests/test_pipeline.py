import os
import sys
import tempfile
import unittest
from pathlib import Path
from types import SimpleNamespace
from unittest.mock import AsyncMock, MagicMock, patch

BACKEND_DIR = Path(__file__).resolve().parent.parent
if str(BACKEND_DIR) not in sys.path:
    sys.path.insert(0, str(BACKEND_DIR))

os.environ.setdefault("DEBUG", "false")
os.environ.setdefault("GEMINI_API_KEY", "test-key-not-used")

from workers.tasks import _run_pipeline, process_translation_job


class TestPipeline(unittest.IsolatedAsyncioTestCase):
    def setUp(self):
        self.tmp_dir = tempfile.TemporaryDirectory()
        self.tmp_path = Path(self.tmp_dir.name)
        self.input_audio = self.tmp_path / "input.wav"
        self.input_audio.write_bytes(b"RIFF....WAVEfmt ")

    def tearDown(self):
        self.tmp_dir.cleanup()

    @patch("workers.tasks._run_pipeline", new_callable=AsyncMock)
    @patch("workers.tasks.update_job", new_callable=AsyncMock)
    @patch("workers.tasks.AsyncSessionLocal")
    async def test_process_translation_job_failure_updates_status(
        self, mock_session_cls, mock_update_job, mock_run_pipeline
    ):
        mock_db = AsyncMock()
        mock_session_cls.return_value.__aenter__.return_value = mock_db
        mock_run_pipeline.side_effect = RuntimeError("Pipeline exploded")

        await process_translation_job("job-123")

        mock_update_job.assert_awaited()
        last_kwargs = mock_update_job.call_args.kwargs
        self.assertEqual(last_kwargs.get("status"), "failed")
        self.assertIn("Pipeline exploded", last_kwargs.get("error", ""))

    @patch("workers.tasks.get_job", new_callable=AsyncMock, return_value=None)
    @patch("workers.tasks.AsyncSessionLocal")
    async def test_run_pipeline_missing_job_returns_cleanly(self, mock_session_cls, _mock_get_job):
        mock_db = AsyncMock()
        mock_session_cls.return_value.__aenter__.return_value = mock_db

        # Should return without raising when job is not found
        await _run_pipeline("missing-job")

    @patch("workers.tasks.update_job", new_callable=AsyncMock)
    @patch("workers.tasks.create_static_video", new_callable=AsyncMock)
    @patch("workers.tasks.generate_audio_output", new_callable=AsyncMock)
    @patch("workers.tasks.generate_vtt")
    @patch("workers.tasks.generate_srt")
    @patch("workers.tasks.generate_tts_audio", new_callable=AsyncMock)
    @patch("workers.tasks.transcribe_and_translate_audio", new_callable=AsyncMock)
    @patch("workers.tasks.run_subprocess", new_callable=AsyncMock, return_value=(0, "", ""))
    @patch("workers.tasks.get_job", new_callable=AsyncMock)
    @patch("workers.tasks.AsyncSessionLocal")
    async def test_run_pipeline_audio_success_state_transitions(
        self,
        mock_session_cls,
        mock_get_job,
        _mock_subprocess,
        mock_transcribe,
        mock_tts,
        _mock_srt,
        _mock_vtt,
        mock_gen_audio,
        mock_static_video,
        mock_update_job,
    ):
        mock_db = AsyncMock()
        mock_session_cls.return_value.__aenter__.return_value = mock_db

        job = SimpleNamespace(
            id="job-ok",
            media_type="audio",
            file_path=str(self.input_audio),
            source_url=None,
            target_language="es",
            voice="es_ES-davefx-medium",
            preserve_background_audio=False,
            background_audio_volume=0.2,
            embed_subtitles=False,
        )
        mock_get_job.return_value = job
        mock_transcribe.return_value = {
            "language": "en",
            "segments": [{"start": 0.0, "end": 1.5, "text": "Hi", "translated_text": "Hola"}],
        }
        tts_file = self.tmp_path / "tts_0.wav"
        tts_file.write_bytes(b"RIFF....WAVEfmt ")
        mock_tts.return_value = tts_file
        mock_gen_audio.return_value = self.tmp_path / "translated_audio.wav"
        mock_static_video.return_value = self.tmp_path / "output.mp4"

        with patch("workers.tasks.settings.OUTPUT_DIR", self.tmp_path):
            await _run_pipeline("job-ok")

        statuses = [
            call.kwargs.get("status")
            for call in mock_update_job.call_args_list
            if "status" in call.kwargs
        ]
        self.assertIn("completed", statuses)


if __name__ == "__main__":
    unittest.main()

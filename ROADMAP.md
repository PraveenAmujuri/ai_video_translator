# EchoX Roadmap

> **Note:** This roadmap outlines potential future improvements and areas of focus for EchoX. Items listed below are **proposed goals**, not guaranteed deliverables or timelines, and are distinct from currently implemented features described in [README.md](README.md).

---

## Short-term

- **Improve documentation**: Keep contributor guides, API documentation, and architecture diagrams aligned with the codebase.
- **Improve transcription reliability**: Handle edge cases in noisy audio, long-form recordings, and varied accents during speech-to-text processing.
- **Improve translation error handling**: Provide clearer error messages, retry/fallback handling for transient Gemini API failures, and better validation of timed JSON segments.
- **Improve testing coverage**: Expand automated unit and integration tests across the FastAPI backend, React frontend, and Tauri desktop client.

---

## Medium-term

- **Expand language support**: Add support for additional target languages and Piper TTS voice models beyond the currently supported set.
- **Improve translation quality**: Refine prompting and segment-timing alignment to produce more natural-sounding translations that fit original speech durations.
- **Improve voice synthesis**: Explore additional voice options, speaker tone matching, and smoother audio-stretching transitions.
- **Improve processing reliability**: Strengthen background job recovery, cleanup of temporary media files, and handling of large video uploads or streaming downloads.
- **Improve desktop stability**: Enhance cross-platform consistency, local SQLite history management, and real-time log streaming in `EchoXDesktop`.

---

## Long-term

- **Performance improvements**: Optimize ONNX source separation, FFmpeg mixing/HLS segmentation speed, and overall resource usage for lower-spec hardware.
- **Accessibility**: Improve keyboard navigation, screen-reader support, and contrast/UI accessibility across both the web and desktop interfaces.
- **Developer experience**: Streamline local setup, add clearer debugging/logging hooks, and improve CI/test feedback for contributors.
- **Additional audio-processing capabilities**: Explore multi-speaker diarization, finer-grained background/foreground audio balancing, and batch video processing.

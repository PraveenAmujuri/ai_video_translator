# Security Policy

## Reporting a Vulnerability

If you discover a security vulnerability in **EchoX**, please report it responsibly. **Do not open a public GitHub issue** for security vulnerabilities.

Instead, please use **GitHub's Private Vulnerability Reporting** feature on this repository (`Security` -> `Advisories` -> `Report a vulnerability`) so the maintainer can investigate and address the issue privately before public disclosure.

---

## Responsible Disclosure Expectations

When reporting a vulnerability, please include:

- A clear description of the vulnerability and its potential impact.
- Steps to reproduce the issue or a proof-of-concept.
- Affected components (e.g., `backend/`, `frontend/`, `EchoXDesktop/`).

Please allow reasonable time for the maintainer to investigate and release a fix before disclosing the vulnerability publicly.

---

## Supported Versions

Security updates are applied to the latest state of the `main` branch and the most recent release.

---

## API Key and Credential Protection

EchoX relies on external API credentials (such as `GEMINI_API_KEY`) to perform speech transcription and translation.

**Never commit sensitive information to the repository**, including:

- `.env` files or any file containing `GEMINI_API_KEY` or other API tokens.
- SSL/TLS private keys, Certbot certificates, or server credentials.
- Local SQLite databases (`translator.db`) containing user job metadata.
- Uploaded user media files or generated output artifacts.

Always use environment variables or local `.env` files (which are excluded via `.gitignore`) for secrets.

---

## User Data and Privacy Considerations

- **Uploaded Media & Streams**: Video and audio files uploaded to the backend are processed locally with FFmpeg, ONNX Runtime, and Piper TTS, while extracted vocal audio is sent to the Google Gemini API for transcription and translation.
- **Data Minimization**: Contributors and self-hosters should avoid logging raw user media paths, API keys, or personal data in application logs.
- **Privacy Policy**: For additional details on data handling, see [PRIVACY.md](PRIVACY.md).

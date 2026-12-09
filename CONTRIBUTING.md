# Contributing to EchoX

Thank you for your interest in contributing to **EchoX — AI Video Translator & Dubbing Suite**! Contributions from the community help improve transcription accuracy, dubbing quality, desktop stability, and developer experience.

Before contributing, please review our [Code of Conduct](CODE_OF_CONDUCT.md) and [Security Policy](SECURITY.md).

---

## Prerequisites

Make sure you have the following installed on your machine:

- **Python**: `3.10` or higher
- **Node.js**: `18.x` or higher
- **FFmpeg**: Installed and available in your system `PATH` (required for audio extraction, mixing, and HLS segmentation)
- **Rust**: `1.75` or higher (only required if building or running the `EchoXDesktop` Tauri application)
- **Git**: For version control

---

## Local Development Setup

### 1. Clone the Repository

```bash
git clone https://github.com/PraveenAmujuri/ai_video_translator.git
cd ai_video_translator
```

### 2. Backend Setup (`backend/`)

1. Navigate to the backend directory:
   ```bash
   cd backend
   ```
2. Create and activate a Python virtual environment:
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows: .\venv\Scripts\activate
   ```
3. Install Python dependencies:
   ```bash
   pip install -r requirements.txt
   ```
4. Create a `.env` file in `backend/` with your configuration:
   ```env
   GEMINI_API_KEY=your_gemini_api_key_here
   DATABASE_URL=sqlite+aiosqlite:///./translator.db
   UPLOAD_DIR=./uploads
   OUTPUT_DIR=./outputs
   HLS_DIR=./hls
   DEBUG=False
   CORS_ORIGINS=["http://localhost:3000","http://localhost:5173","http://localhost"]
   ```
5. Start the FastAPI development server:
   ```bash
   uvicorn main:app --reload --port 8000
   ```

### 3. Frontend Setup (`frontend/`)

1. Navigate to the frontend directory:
   ```bash
   cd frontend
   ```
2. Install Node.js dependencies:
   ```bash
   npm install
   ```
3. Start the Vite development server:
   ```bash
   npm run dev
   ```

### 4. Desktop Application Setup (`EchoXDesktop/`)

1. Navigate to the desktop directory:
   ```bash
   cd EchoXDesktop
   ```
2. Install Node.js dependencies:
   ```bash
   npm install
   ```
3. Start the Tauri desktop app in development mode:
   ```bash
   npm run tauri dev
   ```

---

## Testing, Linting, and Building

Run only the commands supported by the existing project configuration:

### Frontend (`frontend/`)
- **Lint**: `npm run lint` (runs `eslint .`)
- **Build**: `npm run build` (runs `vite build`)
- **Preview production build**: `npm run preview`

### Desktop (`EchoXDesktop/`)
- **Type-check & Build**: `npm run build` (runs `tsc && vite build`)
- **Tauri Build**: `npm run tauri build`

### Backend (`backend/`)
- **Pipeline script**: `python test_pipeline_direct.py` (direct pipeline test script in `backend/`)

---

## Branch Naming Conventions

Use descriptive branch names prefixed by the type of work:

- `feat/<short-description>` — New features or enhancements
- `fix/<short-description>` — Bug fixes
- `docs/<short-description>` — Documentation updates
- `refactor/<short-description>` — Code refactoring without functional changes
- `chore/<short-description>` — Maintenance or tooling updates

---

## Commit Message Guidelines

Write clear, concise commit messages in the imperative mood (e.g., `Add SRT export validation`, `Fix FFmpeg audio sync offset`). Keep the subject line under 72 characters and explain *why* the change was made in the body if needed.

---

## Pull Request Process

1. Fork the repository and create a new branch from `main`.
2. Make your changes, keeping scope focused and avoiding unrelated edits.
3. Verify that existing builds and lint checks pass (`npm run lint`, `npm run build` where applicable).
4. Ensure no `.env` files, API keys, or generated media artifacts are included in your diff.
5. Open a Pull Request against `main` with a clear description of the problem, solution, and how it was tested.

---

## Reporting Bugs

When opening a bug report on GitHub Issues, please include:

- A clear, descriptive title.
- Steps to reproduce the issue.
- Expected behavior vs. actual behavior.
- Relevant logs or error messages (with any API keys or sensitive paths redacted).
- Your environment details (OS, Python/Node/Rust versions, Web vs. Desktop).

---

## Requesting Features

When proposing a new feature on GitHub Issues, please include:

- The problem or use case you are trying to solve.
- A description of the proposed behavior.
- Any relevant context, mockups, or constraints.

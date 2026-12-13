# WorldForge Backend

Python + FastAPI backend service for **WorldForge**, an action-conditioned generative world model simulator.

> [!NOTE]
> This directory currently provides the initial modular backend foundation (`GET /health`, configuration, schemas, and package structure). The generative world model (`PyTorch` / `Hugging Face Diffusers`), `OpenCV` frame processing, and `WebRTC` streaming layers are reserved as modular packages and have not been implemented yet.

---

## Package Structure

```text
backend/
├── .gitignore
├── README.md
├── requirements.txt
├── app/
│   ├── __init__.py
│   ├── main.py              # FastAPI entry point and application factory
│   ├── core/
│   │   ├── __init__.py
│   │   └── config.py        # Pydantic settings (WORLDFORGE_* env vars)
│   ├── api/
│   │   ├── __init__.py
│   │   ├── router.py        # Root and versioned (/api/v1) router wiring
│   │   └── routes/
│   │       ├── __init__.py
│   │       └── health.py    # GET /health endpoint
│   ├── schemas/
│   │   ├── __init__.py
│   │   └── health.py        # HealthResponse Pydantic schema
│   ├── services/            # Planned: simulation session & action orchestration
│   ├── models/              # Planned: PyTorch & Diffusers world model adapters
│   ├── vision/              # Planned: OpenCV preprocessing & frame utilities
│   └── streaming/           # Planned: WebRTC signaling & media stream handlers
└── tests/
    ├── __init__.py
    └── test_health.py       # Unit test for GET /health
```

---

## Prerequisites

- Python 3.12+ (recommended; tested with Python 3.12)
- `pip` (or `uv`)

---

## Setup & Installation

Run all commands from the `backend/` directory:

```bash
cd backend
```

### 1. Create and activate a virtual environment

```bash
python3.12 -m venv .venv
source .venv/bin/activate
```

*(If your default `python3` is 3.12 or 3.13, `python3 -m venv .venv` works as well. On Windows PowerShell, activate with `.venv\Scripts\Activate.ps1`.)*

### 2. Install dependencies

```bash
pip install --upgrade pip
pip install -r requirements.txt
```

---

## Running the Server

Start the FastAPI development server with Uvicorn from `backend/`:

```bash
uvicorn app.main:app --reload --host 127.0.0.1 --port 8000
```

Once running, the following URLs are available:
- **Health Check:** http://127.0.0.1:8000/health
- **Interactive API Docs (Swagger UI):** http://127.0.0.1:8000/docs
- **OpenAPI Schema:** http://127.0.0.1:8000/openapi.json

### Example `GET /health` Response

```json
{
  "status": "ok",
  "service": "WorldForge Backend",
  "version": "0.1.0",
  "environment": "development",
  "timestamp": "2026-12-11T13:55:00.123456Z"
}
```

---

## Configuration

Settings in `app/core/config.py` can be overridden via environment variables prefixed with `WORLDFORGE_` or a local `backend/.env` file:

| Variable | Default | Description |
| :--- | :--- | :--- |
| `WORLDFORGE_APP_NAME` | `WorldForge Backend` | Service name reported by FastAPI and `/health` |
| `WORLDFORGE_ENVIRONMENT` | `development` | Runtime environment label |
| `WORLDFORGE_DEBUG` | `true` | FastAPI debug flag |
| `WORLDFORGE_HOST` | `127.0.0.1` | Default server bind host |
| `WORLDFORGE_PORT` | `8000` | Default server bind port |
| `WORLDFORGE_CORS_ORIGINS` | `["http://localhost:3000", "http://localhost:5173"]` | Allowed CORS origins |

---

## Running Tests

From `backend/` with the virtual environment activated:

```bash
pytest
```

# Task 3: Image Caption + Background Removal API

This project provides one API endpoint that:
1. Generates a one-sentence image description using Ollama `moondream`
2. Removes image background using `rembg` (CPU)

## API

- Endpoint: `POST /process`
- Form field: `file` (image)
- Response:

```json
{
  "description": "A person standing on a beach.",
  "processed_image_base64": "iVBORw0KGgoAAAANSUhEUgAA..."
}
```

## Prerequisites

- Python 3.13+
- `uv`
- Ollama installed locally

## Setup

```bash
uv sync
ollama pull moondream
ollama serve
```

Optional custom Ollama URL:

```bash
export OLLAMA_URL=http://localhost:11434/api/generate
```

## Run API

```bash
uv run uvicorn main:app --host 0.0.0.0 --port 8000
```

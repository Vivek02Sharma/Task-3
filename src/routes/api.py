import asyncio
import base64
import os
from fastapi import APIRouter, UploadFile, File, HTTPException
import httpx
from rembg import remove
from starlette.concurrency import run_in_threadpool

router = APIRouter()

OLLAMA_URL = os.getenv("OLLAMA_URL", "http://localhost:11434/api/generate")


async def describe_image_with_ollama(image_b64: str) -> str:
    payload = {
        "model": "moondream",
        "prompt": "Describe the main subject of this image in exactly one short sentence.",
        "images": [image_b64],
        "stream": False,
    }

    async with httpx.AsyncClient(timeout = 60.0) as client:
        response = await client.post(OLLAMA_URL, json = payload)
        response.raise_for_status()

    data = response.json()
    description = (data.get("response") or "").strip()
    if not description:
        raise ValueError("Ollama returned an empty description")
    return description

@router.post("/process")
async def process_image(file: UploadFile = File(...)):
    if not file.content_type or not file.content_type.startswith("image/"):
        raise HTTPException(status_code = 400, detail = "invalid image file")

    try:
        content = await file.read()
        image_b64 = base64.b64encode(content).decode("utf-8")

        description_task = asyncio.create_task(describe_image_with_ollama(image_b64))
        removed_bytes_task = asyncio.create_task(run_in_threadpool(remove, content))

        description, removed_bytes = await asyncio.gather(description_task, removed_bytes_task)
        processed_image_b64 = base64.b64encode(removed_bytes).decode("utf-8")

        return {
            "description": description,
            "processed_image_base64": processed_image_b64,
        }
    except httpx.HTTPError as e:
        raise HTTPException(status_code = 502, detail = f"ollama request failed: {e}")
    except Exception as e:
        raise HTTPException(status_code = 500, detail = str(e))
    
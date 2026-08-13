"""FastAPI entry point for the optional Meshy Distribute Web app."""

import os

from dotenv import load_dotenv

load_dotenv(os.path.join(os.path.dirname(os.path.abspath(__file__)), ".env"))

from fastapi import FastAPI, File, Form, HTTPException, UploadFile  # noqa: E402
from fastapi.middleware.cors import CORSMiddleware  # noqa: E402

import media  # noqa: E402
import provider  # noqa: E402

app = FastAPI(title="Meshy Distribute", version="1.0.0")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173", "http://127.0.0.1:5173"],
    allow_methods=["*"],
    allow_headers=["*"],
)


@app.get("/api/health")
def health():
    return provider.health()


@app.post("/api/generate")
async def generate(file: UploadFile = File(...), context: str = Form("")):
    data = await file.read()
    if not data:
        raise HTTPException(status_code=400, detail="The uploaded file is empty.")
    try:
        b64, mime = media.to_b64(data, file.filename or "", file.content_type or "")
    except Exception as exc:
        raise HTTPException(status_code=400, detail="The uploaded media could not be processed.") from exc

    try:
        return provider.generate(b64, mime, context)
    except provider.ConfigurationError as exc:
        raise HTTPException(status_code=503, detail=str(exc)) from exc
    except provider.GenerationError as exc:
        raise HTTPException(status_code=502, detail=str(exc)) from exc

from contextlib import asynccontextmanager

from fastapi import FastAPI, HTTPException
from fastapi.responses import RedirectResponse

from app.config import settings
from app.db import (
    code_exists,
    get_url_by_code,
    init_db,
    insert_url,
)
from app.schemas import ShortenRequest, ShortenResponse
from app.shortener import generate_unique_code


@asynccontextmanager
async def lifespan(app: FastAPI):
    init_db()
    yield


app = FastAPI(title="URL Shortener", lifespan=lifespan)


@app.post("/shorten", response_model=ShortenResponse)
def shorten_url(payload: ShortenRequest) -> ShortenResponse:
    try:
        code = generate_unique_code(code_exists)
    except RuntimeError:
        raise HTTPException(
            status_code=500,
            detail="Failed to generate unique short code",
        )

    insert_url(code, str(payload.url))
    short_url = f"{settings.BASE_URL}/{code}"

    return ShortenResponse(short_url=short_url)


@app.get("/{code}")
def redirect(code: str) -> RedirectResponse:
    original_url = get_url_by_code(code)

    if original_url is None:
        raise HTTPException(status_code=404, detail="URL not found")

    return RedirectResponse(url=original_url)

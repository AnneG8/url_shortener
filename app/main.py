import logging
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
from app.logging import setup_logging
from app.schemas import ShortenRequest, ShortenResponse
from app.shortener import generate_unique_code

logger = logging.getLogger(__name__)


@asynccontextmanager
async def lifespan(app: FastAPI):
    setup_logging()
    logger.info('Starting application')
    init_db()
    yield
    logger.info('Shutting down application')


app = FastAPI(title='URL Shortener', lifespan=lifespan)


@app.post('/shorten', response_model=ShortenResponse)
def shorten_url(payload: ShortenRequest) -> ShortenResponse:
    logger.debug('Received URL to shorten: %s', payload.url)

    try:
        code = generate_unique_code(code_exists)
    except RuntimeError:
        error_text = 'Failed to generate unique short code'
        logger.exception(error_text)
        raise HTTPException(
            status_code=500,
            detail=error_text,
        )

    insert_url(code, str(payload.url))
    short_url = f'{settings.BASE_URL}/{code}'

    logger.info('Created short URL')
    logger.debug('Created short URL: %s -> %s', short_url, payload.url)

    return ShortenResponse(short_url=short_url)


@app.get('/{code}')
def redirect(code: str) -> RedirectResponse:
    logger.debug('Redirect requested for code: %s', code)

    original_url = get_url_by_code(code)

    if original_url is None:
        logger.warning('Short code not found: %s', code)
        raise HTTPException(status_code=404, detail='URL not found')

    logger.info('Redirecting short code %s', code)
    return RedirectResponse(url=original_url)

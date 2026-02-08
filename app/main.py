from fastapi import FastAPI

from app.db import init_db

app = FastAPI(title="URL Shortener")


@app.on_event("startup")
def on_startup() -> None:
    init_db()

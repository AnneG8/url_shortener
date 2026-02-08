from pathlib import Path

import pytest
from fastapi.testclient import TestClient

from app import db
from app.main import app


@pytest.fixture
def client(tmp_path: Path) -> TestClient:
    test_db_path = tmp_path / 'test.sqlite3'

    db.DB_PATH = test_db_path
    db.init_db()

    return TestClient(app)

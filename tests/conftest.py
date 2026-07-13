import pytest
from pathlib import Path
from utils import storage


@pytest.fixture(autouse=True)
def temp_database(tmp_path):
    db = tmp_path / "database.json"

    db.write_text('{"users": []}')

    original = storage.DATABASE
    storage.DATABASE = db

    yield

    storage.DATABASE = original
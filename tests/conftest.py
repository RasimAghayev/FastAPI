import pytest
from fastapi.testclient import TestClient

from main import app


@pytest.fixture
def client(tmp_path, monkeypatch):
    # The app uses the relative SQLite URL "sqlite://store.db"; run each test in
    # its own empty directory so tests never touch a developer's store.db.
    monkeypatch.chdir(tmp_path)
    with TestClient(app, raise_server_exceptions=False) as test_client:
        yield test_client

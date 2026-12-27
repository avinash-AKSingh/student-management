import os
from unittest.mock import MagicMock

os.environ["MONGO_URI"] = "mongodb://localhost:27017/student_management_test"

import app as app_module


def test_health_ok(monkeypatch):
    mock_cx = MagicMock()
    mock_cx.admin.command.return_value = {"ok": 1}
    monkeypatch.setattr(app_module.mongo, "cx", mock_cx)

    client = app_module.app.test_client()
    res = client.get("/health")
    assert res.status_code == 200


def test_health_db_failure(monkeypatch):
    mock_cx = MagicMock()
    mock_cx.admin.command.side_effect = Exception("db down")
    monkeypatch.setattr(app_module.mongo, "cx", mock_cx)

    client = app_module.app.test_client()
    res = client.get("/health")
    assert res.status_code >= 500


def test_index_renders_with_mocked_db(monkeypatch):
    mock_db = MagicMock()
    mock_db.students.find.return_value = []
    monkeypatch.setattr(app_module.mongo, "db", mock_db)

    client = app_module.app.test_client()
    res = client.get("/")
    assert res.status_code == 200


def test_missing_route():
    client = app_module.app.test_client()
    res = client.get("/nonexistent-route")
    assert res.status_code == 404

"""Personal stars (bookmarks, SPEC §5.5): per item, independent of FSRS and of the ⚑ content reports."""

from __future__ import annotations

import sqlite3

import pytest
from fastapi.testclient import TestClient

from revision.app import create_app
from revision.db import MIGRATIONS, migrate

from .test_api import answer_payload, run_session


@pytest.fixture
def client(cfg, clock):
    c = TestClient(create_app(cfg, clock=clock))
    assert c.put("/api/settings", json={"reserved_exams": []}).status_code == 200
    return c


def star(client, item_id: str, on: bool = True):
    return client.post(f"/api/items/{item_id}/{'star' if on else 'unstar'}")


def test_star_round_trip_and_views(client):
    assert client.get("/api/items/04a-basic").json()["starred"] is False
    r = star(client, "04a-basic")
    assert r.status_code == 200 and r.json() == {"item_id": "04a-basic", "starred": True}
    assert star(client, "04a-basic").json()["starred"] is True  # idempotent
    assert client.get("/api/items/04a-basic").json()["starred"] is True
    d = client.get("/api/cards/04a-basic").json()["items"][0]
    assert d["view"]["starred"] is True and d["state"]["starred_utc"]
    assert star(client, "04a-basic", on=False).json()["starred"] is False
    assert client.get("/api/items/04a-basic").json()["starred"] is False
    assert star(client, "nope").status_code == 404
    assert star(client, "nope", on=False).status_code == 404


def test_star_leaves_scheduling_and_undo_alone(client, conn):
    cols = "fsrs_card_json, state, due_utc, reps, lapses, introduced_utc, suspended"
    before = dict(conn.execute(f"SELECT {cols} FROM items WHERE item_id = 'exam-2023-q30'").fetchone())  # noqa: S608
    star(client, "exam-2023-q30")
    after = dict(conn.execute(f"SELECT {cols} FROM items WHERE item_id = 'exam-2023-q30'").fetchone())  # noqa: S608
    assert after == before
    # a review and its undo do not touch the star, in either direction
    detail = client.get("/api/cards/exam-2023-q30").json()
    client.post("/api/review", json={"item_id": "exam-2023-q30", "session_id": "u", **answer_payload(detail)})
    assert client.get("/api/items/exam-2023-q30").json()["starred"] is True
    star(client, "exam-2023-q30", on=False)
    client.post("/api/undo", json={"session_id": "u"})
    assert client.get("/api/items/exam-2023-q30").json()["starred"] is False
    assert conn.execute("SELECT COUNT(*) FROM review_log").fetchone()[0] == 0


def test_starred_session_covers_every_starred_item_regardless_of_due(client, clock):
    run_session(client, clock, session_id="first")  # everything introduced, nothing due any more
    assert client.get("/api/queue").json()["item"] is None
    starred = {"04a-basic", "exam-2023-q30", "04a-cloze::c2"}
    for i in starred:
        star(client, i)
    reviews = run_session(client, clock, mode="starred", session_id="st")
    assert {r["item"]["item_id"] for r in reviews} == starred
    assert all(r["item"]["starred"] for r in reviews)
    q = client.get("/api/queue", params={"mode": "starred", "session_id": "st"}).json()
    assert q["done"] is True and q["counts"] == {"remaining": 0, "done": 3, "total": 3}
    # filters still apply (e.g. Home → Starred restricted to one lecture)
    q = client.get("/api/queue", params={"mode": "starred", "session_id": "x", "origins": "exam_official"}).json()
    assert q["item"]["item_id"] == "exam-2023-q30" and q["counts"]["total"] == 1


def test_starred_count_and_browse_filter(client):
    for i in ("04a-basic", "exam-2023-q30", "05a-x"):  # 05a is an inactive lecture
        star(client, i)
    client.post("/api/items/exam-2023-q30/suspend")
    ov = client.get("/api/stats/overview").json()
    assert ov["starred"] == 1  # what a Starred session would show: active, not suspended
    hits = client.get("/api/cards", params={"starred": "true"}).json()
    assert sorted(c["id"] for c in hits["cards"]) == ["04a-basic", "05a-x", "exam-2023-q30"]
    row = next(c for c in hits["cards"] if c["id"] == "04a-basic")
    assert row["items"][0]["starred"] is True
    assert client.get("/api/cards", params={"starred": "true", "include_inactive": "false"}).json()["total"] == 2
    q = client.get("/api/queue", params={"mode": "starred", "session_id": "s"}).json()
    assert q["counts"]["total"] == 1 and q["item"]["item_id"] == "04a-basic"


def test_empty_starred_session_is_done(client):
    q = client.get("/api/queue", params={"mode": "starred", "session_id": "s"}).json()
    assert q["item"] is None and q["done"] is True and q["counts"]["total"] == 0


def test_reserved_card_cannot_be_starred(client):
    client.put("/api/settings", json={"reserved_exams": [2025]})
    assert star(client, "exam-2025-q24").status_code == 404


def test_star_survives_content_reload(client):
    star(client, "04a-basic")
    assert client.post("/api/admin/reload").status_code == 200
    assert client.get("/api/items/04a-basic").json()["starred"] is True


def test_migration_from_v1_keeps_items(tmp_path):
    conn = sqlite3.connect(tmp_path / "old.db", isolation_level=None)
    conn.row_factory = sqlite3.Row
    conn.execute("CREATE TABLE schema_version (version INTEGER NOT NULL)")
    conn.execute("INSERT INTO schema_version VALUES (1)")
    for stmt in MIGRATIONS[0].split(";"):
        if stmt.strip():
            conn.execute(stmt)
    conn.execute(
        "INSERT INTO items (item_id, card_id, fsrs_card_json, state, reps, created_utc)"
        " VALUES ('a', 'a', '{}', 'review', 7, 'x')"
    )
    assert migrate(conn) == len(MIGRATIONS) >= 2
    row = conn.execute("SELECT * FROM items WHERE item_id = 'a'").fetchone()
    assert row["reps"] == 7 and row["starred_utc"] is None

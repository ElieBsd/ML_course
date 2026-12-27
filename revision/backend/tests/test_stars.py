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


def test_stars_cli_markdown(client, conn, cfg, content, clock, monkeypatch):
    from typer.testing import CliRunner

    from revision import cli

    for i in ("04b-noise", "exam-2023-q30", "04a-multi", "04a-cloze::c2", "exam-2025-q24"):
        star(client, i)
    client.put("/api/settings", json={"reserved_exams": [2025]})
    for answer, guessed in ((True, False), (False, True)):  # wrong, then right by luck
        body = {"item_id": "exam-2023-q30", "session_id": "s", "answer": answer, "guessed": guessed}
        assert client.post("/api/review", json=body).status_code == 200
    client.post("/api/review", json={"item_id": "04a-multi", "session_id": "s", "answer": [0, 2]})
    before = list(conn.iterdump())

    monkeypatch.setattr(cli, "load_config", lambda: cfg)
    res = CliRunner().invoke(cli.app, ["stars"])
    assert res.exit_code == 0, res.output
    out = res.output
    assert out.startswith("# Starred cards (4)")
    assert "exam-2025-q24" not in out and "lambdas" not in out  # reserved
    order = [
        "## 04a",
        "### Generalization",
        "`exam-2023-q30`",
        "`04a-cloze::c2`",
        "`04a-multi`",
        "## 04b",
        "### BV",
        "`04b-noise`",
    ]
    assert [out.index(s) for s in order] == sorted(out.index(s) for s in order)
    q30 = out[out.index("`exam-2023-q30`") : out.index("`04a-cloze::c2`")]
    assert "correct answer: False" in q30 and "my last answer: False (correct), 2026-10-05" in q30
    assert "errors: 1 of 2 reviews" in q30 and "guessed: yes (last answer), 1 time(s)" in q30
    assert "Final 2023 Q30 (`exam/final-exam-2023-solutions.pdf` p. 2)" in q30
    assert "my last answer: $\\lambda$ ; $w$ (wrong)" in out
    assert "my last answer: never answered" in out
    assert list(conn.iterdump()) == before


def test_readonly_connection_refuses_writes(conn, cfg):
    from revision.db import connect_readonly

    ro = connect_readonly(cfg.db_path)
    with pytest.raises(sqlite3.OperationalError):
        ro.execute("UPDATE items SET starred_utc = 'x'")
    ro.close()

"""Reserved finals (SPEC §5.6): kept unseen for mock exams, hidden from every student-facing route until lifted."""

from __future__ import annotations

import pytest
from fastapi.testclient import TestClient

from revision.app import create_app
from revision.content import final_exam_pdf_year, load_content, mentioned_exam_years

from .conftest import write_content

PDF_2025 = "exam/final-exam-2025-solutions.pdf"
SRC_2025 = {"kind": "exam", "pdf": PDF_2025, "page": 1, "label": "Final 2025 Q44"}


@pytest.fixture
def tree_with_derived(tree):
    """Adds an own card that cites the 2025 final's PDF (built from one of its open questions)."""
    derived = {
        "id": "style-04a-from-2025",
        "type": "tf",
        "origin": "exam_style",
        "lecture": "04a",
        "themes": ["generalization"],
        "priority": "core",
        "added": "2026-10-02",
        "front": "Built from a 2025 open question.",
        "answer": True,
        "explanation": "Because.",
        "sources": [{"kind": "lecture", "pdf": "lectures/04/lecture04a.pdf", "page": 1, "label": "04a"}, SRC_2025],
    }
    mentions = {
        **derived,
        "id": "style-04a-mentions-2024",
        "front": "Same idea as an open question.",
        "explanation": "Built like Final 2024 Q45–46 (open question).",
        "sources": [derived["sources"][0]],
    }
    tree["files"]["cards/04a.yaml"] += [derived, mentions]
    return tree


@pytest.fixture
def rclient(cfg, clock, tree_with_derived):
    """Default settings: finals 2024 and 2025 reserved."""
    write_content(cfg.content_dir, tree_with_derived)
    return TestClient(create_app(cfg, clock=clock))


HIDDEN = {"exam-2025-q24", "style-04a-from-2025", "style-04a-mentions-2024"}


def test_mentioned_years(content):
    card = content.by_id["04a-basic"].card.model_copy(update={"trap": "Like (2025 Q17) and Final 2024 Q45–46; 2023."})
    assert mentioned_exam_years(card) == {2024, 2025}
    assert mentioned_exam_years(content.by_id["04a-basic"].card) == set()


def test_pdf_year():
    assert final_exam_pdf_year(PDF_2025) == 2025
    assert final_exam_pdf_year("exam/final-exam-2024.pdf") == 2024
    assert final_exam_pdf_year("exam/mock-midterm-exam/mock-exam-2018-solutions.pdf") is None
    assert final_exam_pdf_year(None) is None


def test_content_without_reserved(cfg, tree_with_derived):
    write_content(cfg.content_dir, tree_with_derived)
    content = load_content(cfg.content_dir, cfg.repo_root)
    assert content.without_reserved(set()) is content
    view = content.without_reserved({2024, 2025})
    assert HIDDEN <= set(content.by_id) and not HIDDEN & set(view.by_id)
    assert "exam-2023-q30" in view.by_id and "exam-2025-q24" not in view.items
    # the fixture's 2025 Q24 cites the 2023 solutions PDF, so reserving 2023 hides it too
    assert "style-04a-mentions-2024" in content.without_reserved({2025}).by_id  # back when 2024 is lifted
    assert set(content.without_reserved({2023}).by_id) == set(content.by_id) - {"exam-2023-q30", "exam-2025-q24"}


def test_default_settings_reserve_2024_and_2025(rclient):
    assert rclient.get("/api/settings").json()["reserved_exams"] == [2024, 2025]
    meta = rclient.get("/api/meta").json()
    assert {y["year"]: y["cards"] for y in meta["exam_years"]} == {2023: 2, 2025: 2}  # no 2024 question here
    assert meta["lectures"][0]["counts"]["exam_official"] == 1  # 2025 Q24 not counted
    assert rclient.get("/api/health").json()["orphans"] == 0  # reserved items are not orphans


def test_hidden_from_browse_card_and_item(rclient):
    ids = {c["id"] for c in rclient.get("/api/cards").json()["cards"]}
    assert ids and not ids & HIDDEN
    assert rclient.get("/api/cards", params={"origins": "exam_official"}).json()["total"] == 1
    assert rclient.get("/api/cards", params={"q": "5 lambdas"}).json()["total"] == 0
    assert rclient.get("/api/cards/nope").json()["detail"] == "unknown card 'nope'"
    for cid in HIDDEN:
        r = rclient.get(f"/api/cards/{cid}")
        assert r.status_code == 404 and "reserved for a mock exam" in r.json()["detail"]
        assert rclient.get(f"/api/items/{cid}").status_code == 404
        assert rclient.post(f"/api/items/{cid}/suspend").status_code == 404
        r = rclient.post("/api/review", json={"item_id": cid, "answer": True, "mode": "exam"})
        assert r.status_code == 404


@pytest.mark.parametrize(
    "params",
    [
        {"mode": "study"},
        {"mode": "exam"},
        {"mode": "exam", "include_not_due": True},
        {"mode": "drill", "limit": 100},
    ],
)
def test_hidden_from_every_queue_mode(rclient, params):
    seen, last = set(), None
    for _ in range(50):
        q = rclient.get("/api/queue", params={**params, "session_id": "s", **({"exclude": last} if last else {})})
        item = q.json()["item"]
        if item is None:
            break
        seen.add(item["card_id"])
        detail = rclient.get(f"/api/cards/{item['card_id']}").json()["card"]
        body = {"item_id": item["item_id"], "mode": params["mode"], "session_id": "s"}
        if detail["type"] in ("tf", "mcq"):
            body["answer"] = detail["answer"]
        else:
            body["rating"] = 3
        assert rclient.post("/api/review", json=body).status_code == 200
        last = item["item_id"]
    assert seen and not seen & HIDDEN


def test_hidden_from_weak_points_and_stats(rclient, cfg, clock):
    # review the 2025 question while it is visible, then reserve it again: it must vanish from weak/stats
    assert rclient.put("/api/settings", json={"reserved_exams": []}).status_code == 200
    r = rclient.post("/api/review", json={"item_id": "exam-2025-q24", "answer": [1], "mode": "exam"})
    assert r.status_code == 200 and r.json()["correct"] is False
    assert rclient.put("/api/settings", json={"reserved_exams": [2024, 2025]}).status_code == 200
    clock.advance(days=2)
    weak = rclient.get("/api/queue", params={"mode": "weak", "session_id": "w"}).json()
    assert weak["item"] is None or weak["item"]["card_id"] not in HIDDEN
    assert all(i["card_id"] not in HIDDEN for i in rclient.get("/api/stats/weakest").json()["items"])
    assert {x["key"] for x in rclient.get("/api/stats/exam").json()["by_year"]} <= {"2023"}
    assert rclient.get("/api/stats/overview").json()["cards"] == 7  # 10 active cards − 3 reserved


def test_reserved_pdf_pages_and_images_are_refused(rclient):
    page = {"pdf": PDF_2025, "page": 1, "scale": 1}
    assert rclient.get("/api/source/page", params=page).status_code == 403
    assert rclient.get(f"/files/{PDF_2025}").status_code == 403
    assert rclient.get("/content-img/img/exam-2025-q24.png").status_code == 403
    assert rclient.get("/files/exam/final-exam-2023-solutions.pdf").status_code == 200


def test_lifting_one_year(rclient):
    assert rclient.put("/api/settings", json={"reserved_exams": [2025, 2024, 2025]}).json()["reserved_exams"] == [
        2024,
        2025,
    ]
    assert rclient.put("/api/settings", json={"reserved_exams": [1999]}).status_code == 422
    assert rclient.put("/api/settings", json={"reserved_exams": [2024]}).status_code == 200
    ids = {c["id"] for c in rclient.get("/api/cards").json()["cards"]}
    assert {"exam-2025-q24", "style-04a-from-2025"} <= ids and "style-04a-mentions-2024" not in ids
    assert rclient.get("/api/cards/exam-2025-q24").status_code == 200
    page = {"pdf": PDF_2025, "page": 1, "scale": 1}
    assert rclient.get("/api/source/page", params=page).status_code == 200
    assert rclient.get("/content-img/img/exam-2025-q24.png").status_code == 200

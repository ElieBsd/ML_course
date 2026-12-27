"""Markdown listing of the starred cards (`revision stars`), read by Claude to explain them (SPEC §5.5)."""

from __future__ import annotations

import json
import sqlite3

from revision.content import Card, Content, LoadedCard, render_cloze

RATINGS = {1: "Again", 2: "Hard", 3: "Good", 4: "Easy"}


def _inline(text: str) -> str:
    return " ".join(text.split())


def _answer_text(card: Card, answer) -> str:
    if card.type == "tf":
        return "True" if answer else "False"
    choices = card.choices or []
    texts = [_inline(choices[i]) if 0 <= i < len(choices) else f"choice #{i + 1}" for i in answer]
    return " ; ".join(texts) or "(nothing selected)"


def _correct_answer(card: Card, cloze_index: int | None) -> str:
    if card.type in ("tf", "mcq"):
        return _answer_text(card, card.answer)
    if card.type == "cloze":
        return _inline(render_cloze(card.front, cloze_index, reveal=True))
    return _inline(card.back or "")


def _last_answer(lc: LoadedCard, log: sqlite3.Row | None) -> str:
    if log is None:
        return "never answered"
    if log["auto_graded"] and log["answer_json"] is not None:
        out = f"{_answer_text(lc.card, json.loads(log['answer_json']))} ({'correct' if log['correct'] else 'wrong'})"
    else:
        out = f"self-graded {RATINGS[log['rating']]}"
    out += f", {log['reviewed_utc'][:10]}"
    return out + (" (card edited since)" if log["card_hash"] != lc.hash else "")


def _item_markdown(conn: sqlite3.Connection, lc: LoadedCard, row: sqlite3.Row) -> list[str]:
    card = lc.card
    logs = conn.execute("SELECT * FROM review_log WHERE item_id = ? ORDER BY id", (row["item_id"],)).fetchall()
    last = logs[-1] if logs else None
    errors = sum(1 for r in logs if r["rating"] == 1)
    guessed = sum(r["guessed"] for r in logs)
    front = render_cloze(card.front, row["cloze_index"], reveal=False) if card.type == "cloze" else card.front
    out = [f"#### `{row['item_id']}` — {card.type}, {card.origin}" + (" (suspended)" if row["suspended"] else "")]
    out.append("> " + front.strip().replace("\n", "\n> "))
    out += [f"> - {_inline(c)}" for c in card.choices or []]
    out.append("")
    out.append(f"- correct answer: {_correct_answer(card, row['cloze_index'])}")
    out.append(f"- my last answer: {_last_answer(lc, last)}")
    out.append(f"- errors: {errors} of {len(logs)} reviews")
    out.append(f"- guessed: {'yes' if last and last['guessed'] else 'no'} (last answer), {guessed} time(s) in total")
    out.append(
        "- source: "
        + " ; ".join(f"{s.label} (`{s.pdf or s.path}`" + (f" p. {s.page})" if s.page else ")") for s in card.sources)
    )
    return [*out, ""]


def stars_markdown(conn: sqlite3.Connection, content: Content) -> str:
    """Starred items of `content` (pass the view without reserved cards), course order, grouped by
    lecture then by main theme (the card's first one)."""
    groups: dict[str, dict[str, list[tuple[LoadedCard, sqlite3.Row]]]] = {}
    found = []
    for row in conn.execute("SELECT * FROM items WHERE starred_utc IS NOT NULL"):
        entry = content.items.get(row["item_id"])
        if entry is not None:  # else: reserved for a mock exam, or card gone
            found.append((entry[0], row))
    if not found:
        return "No starred cards.\n"
    found.sort(key=lambda f: (content.course_order_key(f[0]), f[1]["cloze_index"] or 0))
    for lc, row in found:
        groups.setdefault(lc.card.lecture, {}).setdefault(lc.card.themes[0], []).append((lc, row))
    out = [f"# Starred cards ({len(found)})", ""]
    for lecture, themes in groups.items():
        out += [f"## {lecture} — {content.lectures[lecture].title}", ""]
        for theme, entries in themes.items():
            out += [f"### {content.themes[theme].label}", ""]
            for lc, row in entries:
                out += _item_markdown(conn, lc, row)
    return "\n".join(out)

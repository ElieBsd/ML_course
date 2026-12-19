# Revision period plan (2026-12-19 → 2027-01-11)

**Source of truth for the revision period:** `/Users/eliebsd/EPFL/Master/M1/S1/planning-revisions/planning.html` (student's decision, 2026-12-19).
It is the day-by-day plan for his three S1 exams (ML Mon 2027-01-11 15:15, CompSec Mon 2027-01-18 15:15, Algebra Mon 2027-01-25 9:15). For ML it overrides older planning notes in this repo; if a doc here contradicts it, the planning wins and the doc gets fixed.

## Files (all in `S1/planning-revisions/`, outside this repo)
| File | Role |
|---|---|
| `planning.html` | The plan itself (open in a browser; checkboxes stored in `localStorage`). Generated, never edited by hand. |
| `generate_planning.py` | The data behind the HTML (one `day(...)` call per date, tasks `T(start, end, subj, block, load, title, detail)`) + rule checks. Read this rather than the 167 kB HTML. |
| `brief.md` § 3 | ML section written 2026-12-18: exam facts, state of the student, blocks ML-0 … ML-15 (content, duration), traps (§ 3.7), how to work with Claude (§ 3.8). |

Changing the plan (moving or adding a block, the outcome of a weekly "Bilan"): only with the student's go. Edit `generate_planning.py` (and `planning_template.html` for the rules text), then `python3 generate_planning.py`: it runs the § 5.7 rule checks and rewrites `planning.html`. Checkbox state is keyed `date|block|start` in `localStorage`, so past ticks survive a regeneration as long as those three stay the same. Done this way from `ML_course/` on 2026-12-19 (block ML-16).

## How to use it in an ML session
- At the start of any ML session during the period, look up today's ML tasks and work on those first:
  ```bash
  cd /Users/eliebsd/EPFL/Master/M1/S1/planning-revisions && python3 - <<'PY'
  import datetime
  src = open('generate_planning.py').read(); ns = {'__file__': '/nonexistent/x.py'}
  exec(src[:src.index('def mins(t):')], ns)
  d = datetime.date.today().isoformat()
  for s in ns['D'].get(d, {}).get('slots', []):
      if s['kind'] == 'task' and s['subj'] == 'ML': print(s['start'], s['end'], s['block'], s['load'], '|', s['title'], '|', s['detail'])
  PY
  ```
- Record progress in `docs/schedule.md` / `docs/exams.md` as usual; the checkboxes live in the student's browser only.
- **Finals 2024 and 2025 stay closed** until their mock (ML-11 on 2027-01-05, ML-12 on 2027-01-08). Never show their statements or solutions earlier.

## ML milestones in the plan (regenerated 2026-12-19)
| Date | ML block |
|---|---|
| Sat 12-19 | ML-0 reload the app on the iPhone · ML-3 open-question inventory + lab triage (fills the TODO in `docs/exams.md`) · ML-2 catch up 13b (GANs + diffusion) |
| Sun 12-20 / Mon 12-21 | ML-4 pass weeks 1–4 (lasso 03d sl. 10–12 in detail) · ML-5 pass weeks 5–7 |
| 12-22 → 01-01 | app every day + **ML-16 evenings 19:30–20:30 on 12-22, 12-23, 12-28, 12-29, 12-30** (explain the day's wrong/guessed cards, then reread 03d + 04a → 04b + 05a → 05b + 06a → 06b + 07a → 07b); otherwise CompSec + Algebra; 12-25 and 01-01 off |
| Sat 01-02 → Mon 01-04 | ML-9 derivations 1/3–2/3 · ML-6 NN week 8 (01-02) and week 9 (01-04) · ML-7 weeks 10–11 (01-03) · ML-8 weeks 12–13 (01-04) · timed MCQ/TF series 1 |
| Tue 01-05 | **ML-11 mock = Final 2024** (8:00–11:00) + correction; then lift the 2024 reserve in the app |
| Wed 01-06 / Thu 01-07 | ML-9 derivations 3/3 + consolidation · series 2 and 3 · cheat sheet v1 and v2 |
| Fri 01-08 | 09:30–11:30 targeted pass on the weeks 1–7 errors of the 2024 mock (ML-14) · **ML-12 mock = Final 2025 at the real time (15:15–18:15)**, ignore Q41 (PCA) |
| Sat 01-09 | correction 2025 · cheat sheet final, **printed** (deadline) · nothing new after this evening |
| Sun 01-10 | light day, ends 17:00 |
| Mon 01-11 | light morning, no sport, exam 15:15 |

Totals: ≈ 88 h of ML (≈ 14 h on weeks 1–7 passes + evenings) (app ≈ 17 h, derivations ≈ 13 h, cheat sheet ≈ 8 h, the two mocks ≈ 11 h). App = one session every worked day, new cards capped at 30/day.

## Review of the plan (2026-12-19, after the student's answers)
- **Weeks 1–7 are not solid** (student, 2026-12-19): studied in depth in Sept–Oct, but only by reading and detailing the slides, and largely forgotten since. Brief § 3.3 ("plutôt solides") is wrong on this point. Consequence: the plan's order is right after all. Passes 1–7 on 12-20/12-21 match the app's course-order cards for weeks 1–7 (≈ 12-19 → 12-28); the NN and weeks 10–13 passes on 01-02 → 01-04 match the cards for weeks 8–13 (≈ 12-28 → 01-06). **Keep course order and keep ML-6 in January**, even though brief § 1.5 put it before 2027-01-01.
- New cards are all introduced by ≈ 01-06 (≈ 510 visible cards at 30/day). The student is fine with that: cards first seen 01-06 still get ≈ 3 reviews before the exam. The cost is the January load (≈ 30 new + 60–100 due per day, so more than 1 h).
- Small tweak: the 21 cards of 13b can be pulled on 12-19 right after ML-2 (Filtered → lecture 13b), instead of arriving around 01-06.
- **Weeks 1–7 are under-budgeted** (agreed with the student, 2026-12-19). They get 7 h of passes for 16 lectures (≈ 25 min each), against ≈ 15 h for the 12 lectures of weeks 8–13, yet they hold ≈ 52 % of the app cards (265 of 510). **Reinforcement applied in the planning on 2026-12-19** (student's go; new block ML-16, rule checks OK), +7 h without touching CompSec/Algebra:
  - 5 evenings of 1 h, 19:30–20:30, on 12-22, 12-23, 12-28, 12-29, 12-30. Each one: Claude explains the day's wrong or guessed cards (the protocol below needs this time, which the plan does not budget), then a deep reread of the lectures whose cards arrived that day. Order: 03d + 04a → 04b + 05a → 05b + 06a → 06b + 07a → 07b.
  - 01-08, 09:30–11:30: the "jour J rehearsal" becomes a targeted pass on the weeks 1–7 errors of the 2024 mock (the rehearsal itself stays on 01-10/01-11).
  - These evenings are "light" (reading + explanations, nothing new to produce), but they are not bonus: skip one only if the day was really bad.
- 01-02 → 01-09 is dense (6–8 h of ML per day) with thin margins. If a day is lost, apply the planning's sacrifice rules: bonus blocks and passes go first, never the app, 13b, the two mocks or the cheat sheet.

## Understanding, not memorized answers (student's rule, 2026-12-19)
The real risk of the app is learning **which box to tick** without the reasoning. Official questions come back in variants, and an answer known by heart without the reasoning fails on the variant. Protocol:
1. **Before Check**, say in one sentence *why* (for an MCQ, also why the strongest wrong option is wrong). If you can't, you are guessing.
2. **Guessed or unsure = toggle "I guessed"** (`G` key) **even when the answer is right**. The app then rates it Hard and logs `guessed = 1` in `review_log`. A wrong answer is logged automatically.
3. **After each app session** (or in batch the same day), Elie asks Claude about those cards. Claude can list them from the review log (wrong or guessed since the last session) instead of Elie writing them down. Claude explains from the slide pages, with a small worked example, then the rule to keep. Read-only query (checked 2026-12-19); the card ids map to `revision/content/{cards,exams}/<lecture>.yaml`:
   ```bash
   ssh elie@ml-vps 'cd ~/ML_course/revision && .venv/bin/python -c "
   import sqlite3; c = sqlite3.connect(\"file:/var/lib/revision/revision.db?mode=ro\", uri=True)
   for r in c.execute(\"select reviewed_utc, card_id, correct, guessed from review_log where reviewed_utc >= date(\x27now\x27, \x27-1 day\x27) and (correct = 0 or guessed = 1) order by reviewed_utc\"): print(*r)"'
   ```
4. Claude writes each explanation in **`docs/explanations-log.md`** (per lecture: card id, the "why" in 2–4 lines, slide page, linked trap). This log is reread before each mock and feeds the cheat sheet. Wrong or unclear cards go to the ⚑ report as usual.
5. The two mocks (never-seen questions) are the real test of understanding: an error there on a topic whose cards are "mature" means the cards were memorized, so go back to the slides.

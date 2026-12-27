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
- **Mock-exam guard (Elie, 2026-12-22): finals 2024 and 2025 stay closed until their mock** (ML-11 on 2027-01-05, ML-12 on 2027-01-08 at 15:15; if the planning moves a mock, the date moves with it). They are the two most recent finals in `exam/`.
  - Before that: no statement, solution, result or hint from them, in explanations, drills, card discussions or the cheat sheet. Our lecture sheets do cite them (« Exam-relevant points »): skip those citations and use 2016–2023 or the mock midterms instead.
  - They are guarded, not hidden: nothing is removed from the docs, the files stay where they are, the app hides the cards with a toggle per year (Settings). If Elie explicitly asks for one, remind once, then do it.
  - Labs and course sheets are always workable, even when they resemble a guarded question. The guard on a year ends once its mock is sat.

## ML milestones in the plan (checked against `planning.html` 2026-12-27)
| Date | ML block |
|---|---|
| Sat 12-19 | ML-0 reload the app on the iPhone · ML-3 open-question inventory + lab triage (fills the TODO in `docs/exams.md`) · ML-2 catch up 13b (GANs + diffusion) |
| Sun 12-20 / Mon 12-21 | ML-4 pass weeks 1–4 (12-20: 01a → 03b; **12-21 afternoon: 03c + 03d + 04a**, course order restored 2026-12-21) · **12-21 evening: 04b** |
| 12-22 → 01-01 | app every day + **ML-16 evenings 19:30–20:30, one first pass each, in course order (re-plan of 2026-12-21): 12-21 04b, 12-22 05a, 12-23 05b, 12-28 06a, 12-29 06b, 12-30 07a**; **12-31 08:00–09:15: 07b**, then **09:15–11:00 cheat sheet weeks 1–7 (ML-13)**; **starred cards explained by Claude (ML-17): 12-28, 12-29, 12-30 at 18:00 (30 min), 12-31 at 11:35 (45 min), 01-02 at 19:30 (1 h)**; new-card rule since 2026-12-27: see § Weekly review; otherwise CompSec + Algebra; 12-25 and 01-01 off |
| Sat 01-02 → Mon 01-04 | ML-9 derivations 1/4 (01-02) and 2/4 (01-03) · ML-6 NN week 8 (01-02) and week 9 (01-04) · ML-7 weeks 10–11 (01-03) · ML-8 weeks 12–13 (01-04) · timed MCQ/TF series 1 |
| Tue 01-05 | **ML-11 mock = Final 2024** (8:00–11:00) + correction; then lift the 2024 reserve in the app |
| Wed 01-06 / Thu 01-07 | ML-9 derivations 3/4 (01-06) and 4/4 + consolidation (01-07) · series 2 and 3 · cheat sheet v1 and v2 |
| Fri 01-08 | 09:30–11:30 targeted pass on the weeks 1–7 errors of the 2024 mock (ML-14) · **ML-12 mock = Final 2025 at the real time (15:15–18:15)**, ignore Q41 (PCA) |
| Sat 01-09 | correction 2025 · cheat sheet final, **printed** (deadline) · nothing new after this evening |
| Sun 01-10 | light day, ends 17:00 |
| Mon 01-11 | light morning, no sport, exam 15:15 |

Totals: ≈ 96 h of ML (≈ 14 h on weeks 1–7 passes + evenings) (app ≈ 17 h, starred cards ≈ 3 h, derivations ≈ 12 h, cheat sheet ≈ 9.5 h, the two mocks ≈ 11 h). App = one session every worked day, new cards: 10–15 official ones per day from 12-28 to 12-31 (30/day until 12-27).

## Review of the plan (2026-12-19, after the student's answers)
- **Weeks 1–7 are not solid** (student, 2026-12-19): studied in depth in Sept–Oct, but only by reading and detailing the slides, and largely forgotten since. Brief § 3.3 ("plutôt solides") is wrong on this point. Consequence: the plan's order is right after all. Passes 1–7 on 12-20/12-21 match the app's course-order cards for weeks 1–7 (≈ 12-19 → 12-28); the NN and weeks 10–13 passes on 01-02 → 01-04 match the cards for weeks 8–13 (≈ 12-28 → 01-06). **Keep course order and keep ML-6 in January**, even though brief § 1.5 put it before 2027-01-01.
- (⚠ pace superseded on 2026-12-27, see § Weekly review) New cards are all introduced by ≈ 01-06 (≈ 510 visible cards at 30/day). The student is fine with that: cards first seen 01-06 still get ≈ 3 reviews before the exam. The cost is the January load (≈ 30 new + 60–100 due per day, so more than 1 h).
- Small tweak: the 21 cards of 13b can be pulled on 12-19 right after ML-2 (Filtered → lecture 13b), instead of arriving around 01-06.
- **Weeks 1–7 are under-budgeted** (agreed with the student, 2026-12-19). They get 7 h of passes for 16 lectures (≈ 25 min each), against ≈ 15 h for the 12 lectures of weeks 8–13, yet they hold ≈ 52 % of the app cards (265 of 510). **Reinforcement applied in the planning on 2026-12-19** (student's go; new block ML-16, rule checks OK), +7 h without touching CompSec/Algebra:
  - (⚠ dates and order superseded on 2026-12-21: see the milestones table) 5 evenings of 1 h, 19:30–20:30, on 12-22, 12-23, 12-28, 12-29, 12-30. Each one: Claude explains the day's wrong or guessed cards (the protocol below needs this time, which the plan does not budget), then a deep reread of the lectures whose cards arrived that day. Order: 03d + 04a → 04b + 05a → 05b + 06a → 06b + 07a → 07b.
  - 01-08, 09:30–11:30: the "jour J rehearsal" becomes a targeted pass on the weeks 1–7 errors of the 2024 mock (the rehearsal itself stays on 01-10/01-11).
  - These evenings are "light" (reading + explanations, nothing new to produce), but they are not bonus: skip one only if the day was really bad.
- 01-02 → 01-09 is dense (6–8 h of ML per day) with thin margins. If a day is lost, apply the planning's sacrifice rules: bonus blocks and passes go first, never the app, 13b, the two mocks or the cheat sheet.

## Observed pace (for the weekly Bilan)
- 2026-12-19, first app session (14:19–15:52 local): 19 reviews (13 cards: 8 due reviews, 9 learning steps, 1 new, 1 relearning), 6 wrong, 2 guessed. Only ≈ 22 min spent answering cards; ≈ 70 min went into live explanations with Claude (5 cards, graphs, questions log). The queue served the 29 due weeks 1–2 cards first, so almost none of the 30 new cards were reached, and ML-2 (13b, 14:45) started late. Advice given: during the session, mark G / wrong and keep going; do the explanations in one batch after the session (protocol step 3), time-boxed.
- 2026-12-20, ML-4 pass weeks 1–4: much slower than budgeted. By 13:50 only 01a–01c, 02a and 03a were done (02a alone ≈ 2 h, with many questions). The student puts understanding before the schedule ("lire pour lire ne sert à rien"), so when a block overruns, cut whole decks instead of skimming. Decisions taken: 04a/04b dropped (reread on the 12-22 and 12-23 ML-16 evenings); 03b, then the app 14:00–14:45, then Algebra; 03c first and 03d next after Algebra (03d is reread on 12-22, 03c nowhere else); the labs of the 11:15 block (ex02 Ex 1a + 6a, ex03 Theory 1(b)–(d), ≈ 30 min) moved to ML-9 on 2027-01-02 with the student's go (segments rebalanced 1 h 30 / 40 min / 50 min; planning regenerated, rule checks OK). Lesson for ML-5 (2026-12-21, weeks 5–7, 3 h for 6 decks): expect the same pace and decide upfront which decks get the depth. End of day: 01a → 03b done (03c, 03d, 04a, 04b not done); app 76 reviews in 33 min, most new cards seen, exam questions 66/76 right; cheat-sheet block replaced by notes the student took on the side. **Measured pace: ≈ 50–60 min per technical deck, not the ≈ 18 min the plan assumed (factor ≈ 3).** Remaining first passes for weeks 3–7: 03c, 03d, 04a, 04b, 05a, 05b, 06a, 06b, 07a, 07b (10 decks); **re-plan applied the same evening with the student's go**: one deck per evening (see the table above), ML-5 cut to 05a + 05b + 06a, the 12-31 morning used for 07b + slips, ALG-5 to 2027-01-21 (1 h 15). Planning regenerated, rule checks OK; ML 92.4 h, Algebra 58.7 h. Checkbox rule agreed: a ticked box means "settled" (done or moved), not "done in full".
- **2026-12-19 16:05, reset of the Sept–Oct progress (student's request):** he counts everything as new from 01a, as if the app were never used. Backup first (`/var/lib/revision/backups/revision-20261219-1503.db`), then a one-off script: the 12 old items reviewed today got their FSRS state rebuilt by replaying today's reviews from a fresh card (`introduced_utc` = first review today); the 39 old items not reviewed today went back to `new` (fresh card, no dates). `review_log` untouched. Result: 13 introduced today, 17 new left today, 0 old reviews; new cards come in course order from 01a. To undo: restore that backup (README § Production).
- 2026-12-21, app 13:46–14:42: 0 due left, 9 new seen; stopped when the queue reached 03c cards (lecture not reread yet: answering them is guessing). **Course order restored the same day with the student's go:** 05b derives the logistic loss as a negative log-likelihood (03c) and 06a is hinge + ridge (03d), so the 12-20 order (05a–06a in the afternoon, 03c–04b in the evenings) inverted dependencies. New order: 12-21 afternoon 03c + 03d + 04a (57 slides, block ML-4), then one evening each 04b, 05a, 05b, 06a, 06b, 07a, and 07b on 12-31. Planning regenerated, rule checks OK, hours unchanged (ML 92.4 h). Proposed, not yet confirmed by the student: in the midday app session, new cards only from lectures already reread; the new cards of the evening's lecture right after its pass (Custom selection).
- 2026-12-21 end of day: passes 03c, 03d, 04a, 04b all done (03d ≈ 1 h 20). App 95 reviews in 55 min, exam questions 79/95, 16 cards wrong, **0 marked "I guessed"** (again: the G key is not being used, even on a card he said he got right by luck). Explanation backlog: 23 distinct wrong cards over 12-20/12-21, 4 explained (exam-2020-q6, style-03a-gram-pd, exam-2019-q20, style-03d-ridge-factor) → **19 left**, ≈ 1 h at 3 min each: too much for the start of one app session; to be batched by theme.
- **Cheat sheet (student, 2026-12-21):** he takes many side notes during each pass and will give them to Claude to build the sheet. He does not note or retain formulas: the formulas section (per lecture, from the slide PDFs) is Claude's job. So a ML-13 slot can give way to a pass that overran (done on 2026-12-21: 03d took ≈ 1 h 20, 04a moved into the 18:00 cheat-sheet slot).
- 2026-12-23, app after lunch (stopped for Algebra, to be resumed in the evening): 63 reviews in 28.9 min, exam questions 45/63, 7 of the 30 new cards seen; 44 still due (23 new, 6 learning, 15 review). Student's report: on a growing number of cards he recognizes the answer or gets there by doubtful deductions, and he has no time to ask about each one during the session. Many cards (04a above all) rest on formulas he does not have at hand yet, because the cheat sheet does not exist: he answers those at random. **He stars these cards (21 starred) to go through them calmly later: starred = explanation backlog**, to be read along with the wrong/guessed cards of the review log. Consequence: the 04a formulas are the first part of the cheat sheet to extract.
- 2026-12-23 evening, ML-16: 05b pass finished but **very fast** (student's words); on 2026-12-24 he chose to move on without the 5 check questions (log-odds, label coding, SGD step, separable data, unique minimum). Not verified: come back to it only if the 05b cards or a mock show gaps. Catch-up slot if needed: 2026-12-31 morning ("07b + whatever slipped").
- 2026-12-24 → 12-27 (student's report 2026-12-27 + review log): 12-24 app = 19 reviews (17 right), 2 new cards instead of 30; 12-25 off as planned; 12-26 nothing (the only ML slot was optional). He feels he is getting lax in ML and wants to do better and take more time. **State on 2026-12-27 morning:** 102 cards introduced (30 / 25 / 30 / 8 / 7 / 2 per day from 12-19 to 12-24), ≈ 385 visible ones left for 13 app sessions up to 01-09, so ≈ 30/day every day would finish only on 01-09, not 01-06; 71 cards due that day (≈ 32 min at his pace); 24 starred. Advice given: 12-27 = due cards only, no new ones; do not make up the missed new cards. Proposed, not yet confirmed: stop aiming at all new cards, take first those of the lectures already reread.

## Weekly review of 2026-12-27 (decisions approved by the student)
**State:** passes 01a–05b done (05a on the evening of 12-22; 05b very fast on 12-23); 06a → 07b still to do (12-28 → 12-31). App since 12-19: 388 reviews, 317 right (82 %; 71 % on 12-23), 102 cards introduced, 386 visible ones never seen (148 official, 238 not), 24 starred. Confidence: 🔴.
**Goal for 01-03: 🟡**, that is: 05a–07b reread, starred cards explained, at least 70 % on the timed series of 01-02.
1. **Card rule.** 12-27: due cards only. 12-28 → 12-31: due cards, then 10 to 15 new ones, **official questions only**. Official cards always come before the others.
2. **Starred cards = explanation backlog**, grouped by theme and explained by Claude (block ML-17, slots in the table above). The "why" goes to `docs/explanations-log.md`; unstar a card once understood.
3. **Cheat sheet in real blocks, not in small bits.** 12-31, 09:15–11:00: weeks 1–7. Claude prepares a draft before: formulas from the slides, the student's rough Apple Notes (he pastes them on the evening of 12-30), rules and traps taken from the cards and from the 2016–2023 exams. Never from the finals 2024 and 2025. Format: one A4 recto-verso.
4. **January goal:** every visible card seen at least once by 01-09, official ones first, and as many as possible understood. About 8 h of app time are missing between 01-02 and 01-09 *(estimate)*. The slots are **not decided**: Claude proposes them, the student chooses, and the review of 01-03 adjusts them to his real pace. The two mocks and the cheat sheet are not touched.
5. **If a day breaks** (12-28 → 12-30): the CompSec block CS-7 slips to the CompSec period; the ML evening stays.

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
5. **Questions Elie asks explicitly about app cards** go to **`docs/questions-log.html`** (one global self-contained page, dark mode, in French at his request): one `<section>` per lecture in course order, one `<article class="q">` per question with his question, Claude's answer and any interactive graph drawn for him, embedded inline (scripts scoped per graph). Opens offline in a browser (student's request, 2026-12-19). **Slide explanations during a lecture catch-up do NOT go there**: answer in chat, with a diagram shown inline when useful.
6. The two mocks (never-seen questions) are the real test of understanding: an error there on a topic whose cards are "mature" means the cards were memorized, so go back to the slides.

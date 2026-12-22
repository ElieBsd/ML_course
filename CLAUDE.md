# CS-433 Machine Learning (EPFL, Fall 2026) — personal course repo

Fork of the official course repo `epfml/ML_course` (remote `upstream`; `origin` = personal fork).
Contains lecture PDFs, weekly labs (templates + solutions), projects (later), past exams.
Owner: Elie Bsd, M1 student. Agents help with labs, theory, revision, and projects.

## Read this first
- **Revision period 2026-12-19 → exam Mon 2027-01-11 15:15: the source of truth is `../planning-revisions/planning.html`** (day-by-day plan for all 3 S1 exams; data in `generate_planning.py`). Every ML session starts with today's ML tasks from it: how-to, milestones and open review points in `docs/revision-plan.md`. Change the plan only with Elie's go: edit `generate_planning.py`, then run it (it re-checks the rules and rewrites the HTML).
- **Mock-exam guard (Elie, 2026-12-22):** final **2024** (opens 2027-01-05, ML-11) and final **2025** (opens 2027-01-08, ML-12) = the two most recent finals we have, sat in real conditions. Until each one is sat: never show, quote, hint at or reuse its questions, answers or grading remarks, even where our own sheets cite them (say “reserved for the mock” and take another year); open the files only to prepare the mock itself. Guarded, not hidden: if Elie explicitly asks, remind once, then do it. Labs and course sheets stay workable even if they resemble a guarded question. All other years are free practice. Details: `docs/revision-plan.md`.
- `docs/course-overview.md` — grading, deadlines, rooms, staff, links.
- `docs/schedule.md` — week-by-week table with status. **Check here to know where we are in the semester.**
- `docs/lectures/README.md` — index of lecture summary sheets (one per lecture PDF).
- `docs/labs.md` — lab structure, how to run/test, per-lab status.
- `docs/projects.md` — Project 1 / Project 2 info (both descriptions published: deadlines, deliverables, grading).
- `docs/exams.md` — exam inventory, format, grading scales, recurring topics, revision advice. **Exam strategy: MCQ/TF first** (they alone pass the final; § Exam strategy).
- `docs/glossary.md` — course notation (N, D, X, w, L(w), …) and acronyms.
- `docs/history-2025.md` — **the whole 2025 edition is in git history** (`git show '48f3822^:<path>'`): look ahead at labs, lectures, solutions, project descriptions.
- **Ed forum via MCP `edstem`** (CS-433 = course id `3637`): read-only tools (`search_threads`, `list_threads`, `get_course_thread` by `#N`, `list_lessons`, `get_lesson`). **Use it autonomously, no need to ask**, whenever it may help: staff answers, clarifications/errata on labs, exams, P1/P2, deadlines, announcements. Cite the thread `#N`; record durable facts in `docs/`. Never post on Ed (no tool for it; the student posts).
- `revision/` — **revision app** (spaced-repetition cards for this course): spec + milestones + card rules `revision/SPEC.md`, run + VPS operations `revision/README.md` (full VPS runbook: local-only `revision/deploy/VPS.md`, gitignored). Live on the VPS `ml-vps` (tailnet only) since 2026-10-02. Cards = exam-format tf/mcq only, ≤ 20 per lecture, no cloze (2026-10-11); card rework mission: `revision/REWORK.md`.

## Repository layout
```
lectures/NN/lectureNNx_topic.pdf    official slides (formulas are images; use docs/lectures/*.md)
lectures/course_info_sheet.pdf      org info — already summarized in docs/course-overview.md
labs/exNN/exerciseNN.pdf            lab sheet (practical tasks + theory questions)
labs/exNN/template/                 notebooks with `raise NotImplementedError` stubs → student fills these
labs/exNN/solution/                 official solutions (published ~1 week later, pulled from upstream)
labs/exNN/template/test_utils.py    doctest runner: `test(fn)` checks the docstring examples
exam/final-exam-YYYY[-solutions].pdf   finals 2016–2025 (all have solutions)
exam/mock-midterm-exam/             mock midterms 2014, 2015, 2017, 2018 (with solutions)
projects/projectN/                  official P1/P2 material; projects/project2/CLAUDE.md = our P2 context
docs/                               agent-facing documentation (this system)
```

## Conventions
- Python 3, NumPy-first. Labs forbid explicit for-loops where vectorization is possible.
- Data matrix `X` is `(N, D)`: rows = samples, columns = features. Weights `w` are `(D,)`.
- Labs/Project 1 MSE uses the `1/(2N)` factor: `L(w) = 1/(2N) Σ (y_n − xₙᵀw)²`. Keep it in lab code. (Loss-functions lecture slides write 1/N; same minimizer.)
- Notebook first cell: `%matplotlib inline`, `%load_ext autoreload`, `%autoreload 2`, `from test_utils import test`.
- Lab functions carry doctests in their docstring; run `test(fn)` after implementing.
- Student work goes in `labs/exNN/template/` (edit the stubs in place). Never modify `solution/`.
- Course language: English. Docs in English. User speaks French; reply in the user's language.
- Do not modify official course files (PDFs, official notebooks, solutions). Sync with `git pull upstream main`.
- Upstream is reset every September; previous editions stay in history (see `docs/history-2025.md`). Lab solutions arrive a few days after each lab (ex02 solution came 2026-09-21; the 2025 rule of withholding ex02–ex07 until the P1 deadline does not seem to apply in 2026).

## Documentation maintenance (mandatory for every agent)
- `docs/lectures/*.md` are an **index**, not a substitute: for any question on course content, locate the section with the sheet, then read those pages of the PDF itself (`pdftotext -f N -l M -layout`). Formulas in the sheets are reconstructed from image-based slides; the PDF is the source of truth. For other docs (`schedule`, `labs`, `projects`, `exams`), read the doc first and open the PDF only if it is insufficient — then update the doc.
- New `lectures/NN/` folder → create `docs/lectures/NN-<topic>.md` (use the existing sheets as the format), add a row to `docs/lectures/README.md`, mark the week in `docs/schedule.md`, add new notation to `docs/glossary.md`.
- New or completed `labs/exNN/` → update the lab's row/section in `docs/labs.md` (status, gotchas, what was hard) and `docs/schedule.md`.
- Project starts → fill `docs/projects.md` from the official description PDF and create `projects/projectN/CLAUDE.md` (team, deadlines, structure, how to run).
- **Both lectures of the week** caught up by the student → write that week's cards (never before, never lecture by lecture) (`revision/SPEC.md` §8), run `uv run revision content check`, commit, push, deploy (`ssh elie@ml-vps '~/ML_course/revision/deploy/update.sh'`, ask first). Start every content session by processing open card reports (`revision/README.md` § Production).
- Always keep the ✅/⏳ status column in `docs/schedule.md` current.
- Keep this file under 80 lines. Details go in `docs/`, not here.
- Write dates as absolute (e.g. `2026-10-29`), never "next week".
- Git commits: **title line only** — no body/description, no `Co-Authored-By` or attribution lines (user's choice, 2026-09-17).
- When a fact is unknown, write `TODO — not yet published (as of YYYY-MM-DD)`; never invent.
- Extract PDF text with `pdftotext -layout file.pdf out.txt` (installed). Formulas are images: reconstruct them from context and mark them as reconstructed if unsure. Handwritten annotations (`*_annotated.pdf`): `pdftoppm -r 45 -png` + view PNGs (tile pages with PIL to save tokens).

## Working with the student
- He does **not attend lectures**: he catches up each lecture at home from the slide PDF + mediaspace video (the prof annotates slides live). Basic slides go fast; on technical slides he stops and asks questions. Help him understand deeply and tell him what is essential / exam-relevant to note.
- Annotated slides (`lectureNNx_*_annotated.pdf`) arrive upstream 1–2 days after each **Jaggi** lecture: suggest `git pull upstream main` and use them. **Flammarion (lectures 04+) publishes none** — don't wait; the 2025 annotated decks in git history can serve as a proxy when the slides are the same.
- **"Page N" = the slide number printed bottom-right** (= PDF page N+1 because of the title page). Use `pdftoppm -f N+1 -l N+1` to render slide N. **Exception — lecture 04+ (Flammarion decks): slide N = PDF page N** (04b has almost no printed numbers → use PDF page).
- Weekly goal: the two lectures of the week + the Thursday lab. Status of what he has actually caught up: `docs/schedule.md` and `docs/labs.md` — update after each session.
- Project team (P1 & P2): Elie, Gabin, Antoine.

## Key links
- Course site: https://www.epfl.ch/labs/mlo/machine-learning-cs-433/
- Upstream repo: https://github.com/epfml/ML_course
- Ed forum: https://edstem.org/eu/courses/3637/discussion
- Videos: https://mediaspace.epfl.ch/channel/CS-433+Machine+learning/55647
- Previous year site (2025): https://epfml.github.io/cs433-2025/

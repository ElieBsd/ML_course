# Project 2 — ML4Science with the SIP lab (UNIGE)

Context for agents. Official description: `project2_description.pdf` (this folder). Full notes, history and grading rubric: `docs/projects.md` § Project 2.

## Key facts
- **30 % of the course grade.** Deadline **Thu 2026-12-17, 16:00 sharp** on http://mlcourse.epfl.ch (editable until then).
- Team: **Elie Bussod, Gabin Prunet, Antoine Mandly** (EPFL emails elie.bussod, gabin.prunet, antoine.mandly).
- Host lab: **SIP — Stochastic Information Processing, Université de Genève** (Prof. S. Voloshynovskiy; mentor Vitaliy Kinakh). Hosting confirmed by the lab's form 2026-10-28 (row 42 of the course's "ML for science project offerings" sheet).
- **Scope FROZEN 2026-11-08 (team decision, "variant A")** — read `scoping/projet-explique.md` (plain-language version, weekly plan, thesis pages to read) and `scoping/scoping-report.md` (full technical scoping) before any P2 work. Question: do the BPC model's guarantees hold on real, independent data? H1 test the posterior-independence assumption (overdispersion, correlations); H2 a fake-agnostic score derived from BPC (locally most powerful test, image-quality correction); H3 thresholds set from originals only (conformal), P_fa at fixed P_miss with confidence intervals, unseen attacks; baselines = Hamming, PLL, masks + course ML trained with fakes (logistic, SVM, k-NN, small CNN). Light compute: a laptop suffices.
- **Data:** main dataset = **Scantrust CDP dataset on Kaggle** (public, 487 MB, CC BY-NC-ND, real fakes from several attacks, 50 CDPs × 50 prints; needs a Kaggle account). The thesis' Indigo 1x1 mobile set (9.6 GB) is **only a bonus**: `sipcloud.unige.ch` no longer exists in public DNS (checked 2026-11-08), access via the lab (Joakim silent; Vitaliy co-authored a paper on the same data); integrate it only if received by **2026-11-25**.
- **Team self-doc (2026-11-09):** private repo `github.com/ElieBsd/ML-2026-Project2-notes`, local `~/EPFL/Master/M1/S1/ML-2026-Project2-notes` (CLAUDE.md, method spec, protocol, conventions, plan, decisions, AI-usage log). It is the shared source of truth for the team; keep it in sync rather than duplicating here. GitHub account renamed nexiumito → ElieBsd (old URLs redirect).
- Reference code: `github.com/sip-group/snf-it-dis-code` → `pattern-reliability/` — **spec only**: no licence, "Predictor patent project" → reimplement, do not copy into the public repo.

## Deliverables (from the 2026 description)
- **Report**: ≤ 4 pages, LaTeX (template `projects/project1/latex-example-paper/`), meaningful title; + **Ethical risks section** (200–400 words, outside the 4 pages, Digital Ethics Canvas) + **AI-usage statement** in the appendix (keep a log of how Claude/LLMs are used from day one).
- **Code**: team GitHub repo **https://github.com/nexiumito/ML-2026-Project2** (public, owned by Elie, created 2026-11-04; local clone `~/EPFL/Master/M1/S1/ML-2026-Project2`; Antoine and Gabin to be added as collaborators by Elie), link pinned to the final commit; README with organization + reproduction steps; data prep, features, CV, pre-trained models; data > 100 MB → download instructions/script. External libraries/models allowed if cited.
- Grading: solid baselines (trivial baseline first, quantify each addition), reproducibility (all hyperparameters, folds, preprocessing), novelty/creativity (specific problem, why, how, before/after), ethics, write-up quality; host lab suggests the domain-merit grade in January 2027.

## Working rules
- **Never commit or push in the P2 repo** (Elie's rule, 2026-11-04): edit files, then let him commit. Plain human style in that repo: "-" not "—", no placeholder sentences.
- Course ML only where it fits; PyTorch / scikit-learn allowed here (unlike P1).
- Keep every experiment reproducible (seeds, configs); report baselines and ablations with the same CV protocol.
- Dates absolute; update this file and `docs/projects.md` when the repo, data access or topic changes.

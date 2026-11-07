# Project 2 — ML4Science with the SIP lab (UNIGE)

Context for agents. Official description: `project2_description.pdf` (this folder). Full notes, history and grading rubric: `docs/projects.md` § Project 2.

## Key facts
- **30 % of the course grade.** Deadline **Thu 2026-12-17, 16:00 sharp** on http://mlcourse.epfl.ch (editable until then).
- Team: **Elie Bussod, Gabin Prunet, Antoine Mandly** (EPFL emails elie.bussod, gabin.prunet, antoine.mandly).
- Host lab: **SIP — Stochastic Information Processing, Université de Genève** (Prof. S. Voloshynovskiy; mentor Vitaliy Kinakh). Hosting confirmed by the lab's form 2026-10-28 (row 42 of the course's "ML for science project offerings" sheet).
- Topic (draft): authentication of **copy detection patterns (CDP)** — reproduce the thesis' codebook / pattern-reliability baselines (BPC model, masked Hamming / PLL), then course-style ML on the 512-d codebook features with proper CV; protocols: unseen fakes, cross-device (iPhone ↔ Samsung), cross-printer; optional CNN on raw images. Data: Indigo 1x1 base (scanner subset public on sipcloud; phone captures via the lab). **Access goes through Joakim Tutt** (Vitaliy, 2026-11-04); no reply from Joakim as of 2026-11-07 → start without data, chase him when it blocks.
- Reference code: `github.com/sip-group/snf-it-dis-code` → `pattern-reliability/`.

## Deliverables (from the 2026 description)
- **Report**: ≤ 4 pages, LaTeX (template `projects/project1/latex-example-paper/`), meaningful title; + **Ethical risks section** (200–400 words, outside the 4 pages, Digital Ethics Canvas) + **AI-usage statement** in the appendix (keep a log of how Claude/LLMs are used from day one).
- **Code**: team GitHub repo **https://github.com/nexiumito/ML-2026-Project2** (public, owned by Elie, created 2026-11-04; local clone `~/EPFL/Master/M1/S1/ML-2026-Project2`; Antoine and Gabin to be added as collaborators by Elie), link pinned to the final commit; README with organization + reproduction steps; data prep, features, CV, pre-trained models; data > 100 MB → download instructions/script. External libraries/models allowed if cited.
- Grading: solid baselines (trivial baseline first, quantify each addition), reproducibility (all hyperparameters, folds, preprocessing), novelty/creativity (specific problem, why, how, before/after), ethics, write-up quality; host lab suggests the domain-merit grade in January 2027.

## Working rules
- **Never commit or push in the P2 repo** (Elie's rule, 2026-11-04): edit files, then let him commit. Plain human style in that repo: "-" not "—", no placeholder sentences.
- Course ML only where it fits; PyTorch / scikit-learn allowed here (unlike P1).
- Keep every experiment reproducible (seeds, configs); report baselines and ablations with the same CV protocol.
- Dates absolute; update this file and `docs/projects.md` when the repo, data access or topic changes.

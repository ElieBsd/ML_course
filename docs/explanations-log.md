# Explanations log (revision period)

Explanations Claude gave on cards Elie got wrong or **guessed** (protocol: `docs/revision-plan.md` § Understanding, not memorized answers).
Goal: keep the *why*, not the answer. Reread before each mock (2027-01-05, 2027-01-08) and use it for the cheat sheet.

Format, one entry per card, grouped by lecture:
`- **<card id>** (<date>, wrong | guessed): why, in 2–4 lines. Source: lecture slide/page. Trap: <the confusion to avoid>.`

<!-- Entries start below, one `## <lecture> — <topic>` heading per lecture, in course order. -->

## 02a — Optimization
- **exam-2020-q6** (2026-12-20, wrong; again 2026-12-21): f(x) = −x² is differentiable at 0 but has **no** subgradient there: a subgradient must stay below the graph *everywhere*, and a concave curve always ends up below any line. Convex + differentiable ⇒ ∂f = {∇f}; non-convex ⇒ ∂f can be empty. Source: 02a slide 32. Trap: "differentiable ⇒ a subgradient exists". Details: `docs/questions-log.html` q-02a-7.

## 03a — Least squares
- **style-03a-gram-pd** (2026-12-20, wrong; 2026-12-21 right with shaky reasoning): vᵀX⊤Xv = ‖Xv‖² ≥ 0, so X⊤X is always PSD; = 0 iff Xv = 0, so PD ⇔ rank(X) = D ⇔ unique w★. Rank(X) ≤ min(N, D), not =; N ≥ D is not enough (duplicated feature). Source: 03a slides 6, 10, 11; Final 2021 Q28. Trap: convex (PSD, always) vs strictly convex (PD, full column rank). Details: `docs/questions-log.html` q-03a-1.

## 03c — Maximum likelihood
- **exam-2019-q20** (2026-12-21, wrong): minimizing the probability of error = maximizing the posterior p(x | y) ∝ p(x)·p(y | x) (MAP = Bayes classifier); ML ignores the prior and equals MAP only for a uniform prior. Here p(X = 0) = 1/3: ML threshold y > 1/2, MAP y > 1/2 − ln 2. Source: 05a slides 24–25 (Bayes classifier). Trap: "maximum likelihood" sounds like "most probable x". Details: `docs/questions-log.html` q-03c-1.

## 03d — Ridge and lasso
- **style-03d-ridge-factor** (2026-12-21, wrong): cost a‖y − Xw‖² + b‖w‖² ⇒ w★ = (X⊤X + (b/a)I)⁻¹X⊤y; with 1/(2N) and λ, b/a = 2Nλ. Slide 6 writes λ′ with λ′ = 2Nλ. Source: 03d slide 6. Trap: copying the slide's λ′ as λ. Details: `docs/questions-log.html` q-03d-1.

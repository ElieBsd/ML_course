# Exams

## Inventory (`exam/`)
All finals 2016–2025 have solutions. Format with MC / true-false / open parts since the **2019** edition; 2016–2018 use numbered problems.

| Year (edition) | Held | Exam | Solutions | Pages | Format |
|---|---|---|---|---|---|
| 2025 | 2026-01-15, 15:15–18:15, STCC (Prof. R. West) | `exam/final-exam-2025.pdf` | `exam/final-exam-2025-solutions.pdf` | 23 / 27 | MC + T/F + open |
| 2024 | 2025-01-16, 15:15–18:15, STCC | `exam/final-exam-2024.pdf` | `exam/final-exam-2024-solutions.pdf` | 20 / 21 | MC + T/F + open |
| 2023 | 2024-01-18, 15:15–18:15, STCC | `exam/final-exam-2023.pdf` | `exam/final-exam-2023-solutions.pdf` | 20 / 17 | MC + T/F + open |
| 2022 | 2023-01-20, 15:15–18:15, STCC | `exam/final-exam-2022.pdf` | `exam/final-exam-2022-solutions.pdf` | 24 / 20 | MC + T/F + open |
| 2021 | 2022-01-20, 08:15–11:15, STCC | `exam/final-exam-2021.pdf` | `exam/final-exam-2021-solutions.pdf` | 20 / 21 | MC + T/F + open |
| 2020 | 2021-01-13, 16:15–19:15, STCC | `exam/final-exam-2020.pdf` | `exam/final-exam-2020-solutions.pdf` | 20 / 22 | MC + T/F + open |
| 2019 | 2020-01-15 (Jaggi & Urbanke) | `exam/final-exam-2019.pdf` | `exam/final-exam-2019-solutions.pdf` | 16 / 16 | MC + T/F + open (first of this format) |
| 2018 | 2019-01-17 | `exam/final-exam-2018.pdf` | `exam/final-exam-2018-solutions.pdf` | 22 / 29 | numbered problems, 1–2.5 pts each (MC/short) |
| 2017 | 2018-01-17 | `exam/final-exam-2017.pdf` | `exam/final-exam-2017-solutions.pdf` | 20 / 20 | numbered problems, 1–1.5 pts each (MC/short) |
| 2016 | 2017-01-16, 16:15–19:15 (Jaggi & Urbanke) | `exam/final-exam-2016.pdf` | `exam/final-exam-2016-solutions.pdf` | 18 / 18 | 5 problems (I: 57 pts MC-ish, II–V: 5/10/10/20) ; exam was 60 % then |

Mock midterms (`exam/mock-midterm-exam/`, short derivation problems, mid-November of the respective year — **there is no midterm in 2026**, useful as extra theory exercises on the first half: regression, MAE subgradient, multi-output regression, ridge, logistic regression, …):
| Year | Exam | Solutions | Pages |
|---|---|---|---|
| 2014 | `mock-exam-2014.pdf` | `mock-exam-2014-solutions.pdf` | 6 / 9 |
| 2015 | `mock-exam-2015.pdf` | `mock-exam-2015-solutions.pdf` | 8 / 5 |
| 2017 | `mock-exam-2017.pdf` | `mock-exam-2017-solutions.pdf` | 5 / 5 |
| 2018 | `mock-exam-2018.pdf` (2018-11-19) | `mock-exam-2018-solutions.pdf` | 6 / 7 |

## Question index (revision app)
Every question of finals 2016–2025 and of the mock midterms is classified in `revision/content/exam-index.yaml` (S3, 2026-10-02):
type (mcq / tf / open), topic, course areas, lectures (once caught up), status (pending / added / open-excluded / excluded = not in the 2026 syllabus: Bayes nets & factor graphs, exponential family / GLM / duplicate), page in the solutions PDF.
431 entries: 105 open-excluded, 17 out of syllabus (9 Bayes nets + 8 exponential family/GLM, excluded 2026-10-09: not in lecture 05), 10 duplicates (mock 2017 MC items repeated in mock 2018; mock 2018 5i = Final 2017 P1). Status 2026-10-09: 108 added (through week 5), 191 pending. Official questions become cards in the revision app as their lectures are caught up (`revision/SPEC.md` §8.3).
Known slips in official solutions: 2025 Q5 solution text says "(b)" but the ticked box (correct) is −(1/N)Xᵀ(y−Xw); 2021 Q6 solution discusses an "f5" absent from the question; 2017 P8 solution places the row loosely (row i of the derivative = j-th row of W); 2025 Q2 solution writes P(y = −1 | x = 1) for the second factor (same value σ(−w)); 2024 Q23 solution's "D = 2C + B" argument is muddled (XOR labels are the real reason); 2024 Q8 official statement "linear regression predicts class labels directly" is loose; 2023 Q20 was not counted (ambiguous); 2024 Q22 (diffusion) solution text talks about "predicting the exact noise" but the ticked (correct) FALSE statement is "diffusion trains two separate models, forward and backward" (the forward process is fixed).

## 2027 exam (this edition)
- **Mon 2027-01-11, 15:15–18:15** (IS-Academia, given by the student 2026-12-18). Room: **STCC – Garden Full** (IS-Academia, screenshot by Elie 2026-12-18). First of his three S1 exams (CompSec 2027-01-18, Algebra 2027-01-25).
- Sample exam 2026 promised by the info sheet: TODO — not yet published (as of 2026-12-18).
- **Finals 2024 and 2025 are reserved as blank mock exams** (student's decision, 2026-12-18): suspend their 80 official cards in the revision app (2024: 39, 2025: 41) and do not show their statements before the mock. Score 2025 without Q41 (PCA, out of scope).
- Revision-app usage as of 2026-12-18: 136 reviews on 51 cards (last 2026-11-14), ~540 cards still new. Revision plan: **`/Users/eliebsd/EPFL/Master/M1/S1/planning-revisions/planning.html` is the source of truth** (student, 2026-12-19; ML blocks detailed in `brief.md` § 3 next to it); how to use it: `docs/revision-plan.md`. Mocks: Final 2024 on 2027-01-05, Final 2025 on 2027-01-08 at 15:15.

## Current format (2019–2025, expected for Jan 2027)
- **180 min**, closed book, **one double-sided A4 cheat sheet** (hand-written or ≥ 11 pt in 2020 rules), no electronics. Held at SwissTech (STCC). Each student gets a different (shuffled) version. Booklet of 20 pages; answers only in the booklet; last 2 pages scrap.
- "This exam has many questions. We do not expect you to solve all of them even for the best grade."
- **Part 1 — Multiple choice:** exactly one correct answer (some "select all that apply"), **2 pts** correct / 0 otherwise (no negative points). 2025: Q1–Q28; 2024: Q1–Q25; 2023: Q1–Q12.
- **Part 2 — True/False:** **1.5 pts** correct / 0 otherwise. 2025: Q29–Q42; 2024: Q26–Q39; 2023: Q13–Q32.
- **Part 3 — Open questions:** 2–5 themed problems with sub-questions worth 1–8 pts each; "answer must be justified with all steps"; boxes are for graders. 2025: Q43–Q51 (≈38 pts: ridge bias 3, momentum variance 3, MLE 3, EM light bulbs 8, backprop/scaling 7, PPO 3, bias–variance 2, symmetric init 5, diffusion forward marginals 4). 2024: Q40–Q46 (convexity 3, logistic loss 3, kernels 1+4+2, ReLU nets implementing identity/max 4+6). 2023: Q33–Q42 (NN/GeLU, GMM/EM derivations, weighted objectives, diffusion score matching).
- Totals: **2025 = 28×2 + 14×1.5 + 38 = 115 pts**; **2024 = 25×2 + 14×1.5 + 23 = 94 pts** (open: 3+3+1+4+2+4+6).
- **Grading scale (Jaggi on Ed, seen 2026-11-28; exam grade before combining with projects):** 2025: 86.0 pts → 6.0, 55.0 pts → 4.0 (≈ 75 % / 48 % of 115); 2024: 76.5 pts → 6.0, 45.8 pts → 4.0 (≈ 81 % / 49 % of 94). If linear in between (assumption): ≈ 15.5 pts per grade point; 5.0 ≈ 61 % (2025) / 65 % (2024). "Average in projects is typically higher than in exam." Takeaway: ~50 % of the points for a 4, ~75–80 % for a 6; MC + T/F alone (71–77 pts) exceed the 4.0 threshold.
- **Scope (staff on Ed, 2026-11-26/12-02):** "all lecture (and exercise) materials can be exam materials" (#258, asked about the week-10 ethics/fairness lecture); coding questions are "unlikely but not impossible (see also old exams)" (#251). **Only this year's materials** are in scope (staff, #286, 2026-12-15): topics seen only in past finals (PCA/SVD/kernel PCA, exponential family/GLMs, Bayes nets/factor graphs, surrogate-loss calibration, Perceptron mistake bound, Newton's method) are out unless they appear in the 2026 slides/labs. Open as of 2026-12-17: which diffusion derivations of 13b must be reproduced (#291). The 11 PCA/SVD questions of past finals are marked `excluded` in `revision/content/exam-index.yaml` (2026-12-18). Staff answers 2026-12-12: the cheat sheet may be **typed or handwritten** (#266); marking vectors/matrices (arrow, underline) is **optional** (#274).

## Recurring topics (from 2023–2025 question labels)
Linear regression & least squares (gradient of MSE, Hessian complexity, projection matrix, orthogonal design, feature scaling/centering) · ridge/lasso (d > n, bias of ridge) · MLE (2025 Q45: MLE of U(0, θ) from iid data → likelihood θ⁻ⁿ·1[θ ≥ max xᵢ], derivative never zero, θ̂ = max xᵢ; 2025 Q2: logistic MLE on 2 points → w = 0) · optimization (GD convergence on convex loss, SGD unbiasedness, momentum, 0-1 loss unsuitability, MAE robustness) · logistic regression (MLE on tiny datasets, SGD step) · SVM (soft-margin, support vectors, L1-SVM, advantages) · k-NN (non-parametric, training cost, bias–variance in K, 1-NN generalization bound) · kernels (validity, sums/products of kernels, polynomial kernel proofs, kernel trick) · generalization (Hoeffding, overfitting on test data, cross-validation / model selection, bias–variance decomposition) · neural nets (ReLU nets implementing functions, backprop by hand, receptive fields/pooling in CNNs, batch norm, GeLU, symmetric initialization) · transformers (attention formula, causal mask, complexity O(n²), BERT vs GPT objectives, in-context learning, 3-D parallelism) · adversarial ML (FGSM, adversarial risk, robustness/accuracy trade-off) · fairness (independence / FPR criteria) · unsupervised (k-means, k-means++, GMM, EM E/M-steps by hand, PCA ↔ k-means as matrix factorization) · matrix factorization for recommenders · text representation (FastText, word embeddings) · generative models (GANs discriminator, diffusion forward process, denoising score matching) · contrastive / self-supervised learning · RL basics (PPO in 2025).

## Lab theory questions ↔ past exams (checked 2026-12-17)
Lab theory = proofs **and** calculations (gradients, Hessians, complexities, closed forms). Direct echoes in the 2023–2025 finals:
- Convexity proofs (ex03 §1a, ex06 extra theory 1–5, softmax NLL convexity): 2024 Q40 (min/max of convex functions, 3 pts), 2024 Q41 (gradient + convexity of the logistic loss, 3 pts).
- Kernel validity / closure rules (ex07 P1): 2024 Q42–44 (definition + prove (xy + c)^d is not a kernel, 7 pts), 2025 Q26 (MCQ valid kernel), 2025 Q35 (TF: κ₁ − κ₂ not a kernel).
- EMA unrolling of momentum/Adam (ex08 P3): 2025 Q44 (Var of the momentum term → (1−β)/(1+β)·Var[g], 3 pts).
- Receptive field (ex08 P4): 2022 (1×1 conv), 2023 Q26 (avg-pooling TF), 2025 Q11 (attention).
- Complexity (ex03 §1c, ex08 P1): 2025 Q6 (Hessian of the MSE), 2024 Q7 (NN cost quadratic in width).
- Gradient/Hessian of quadratics, MLE (ex10 §1): 2025 Q37 (MSE Hessian = XᵀX/N), 2025 Q45 (MLE of U(0, θ)).
- Adversarial closed forms (ex09 P1): 2024 Q1 (FGSM = ℓ∞ linearization; closed forms exist for simple models).
- Older: subgradients (ex02) in 2016–2022; mixture of linear regressions (ex06) in mock 2015.
Not echoed: label smoothing, He-init variance computation (only qualitative init statements: 2024 Q7, 2025 Q50).

## Exam strategy — MCQ / True-False first (student's decision, 2026-11-28)
- **Priority #1 of all exam prep = the MCQ + T/F parts.** They are worth 71–77 pts, above the 4.0 threshold (45.8–55 pts), so they alone pass the exam and can get close to a very good grade.
- What MCQ + T/F alone give (linear-scale assumption, see grading scale above): 100 % → ≈ **5.4** (2025 scale) / ≈ **5.6** (2024); 90 % → ≈ 4.9 / 5.1; 80 % → ≈ 4.4 / 4.7.
- So a **pass** is comfortable via MCQ/TF (~70 % correct suffices); an **excellent grade (≥ 5.5)** needs near-perfect MCQ/TF **plus** some open-question points.
- Split: ~80 % of revision time on MCQ/TF (revision-app cards, traps, past-exam MCQ/TF in timed conditions), ~20 % on the few standard derivations that recur in Part 3 and give partial credit (K-means steps, MLE, EM E/M-step, gradients/backprop by hand, bias–variance on a toy model).
- **Open questions: target only the recurring derivations** (student's decision, 2026-12-17). **TODO — inventory not done yet (as of 2026-12-17):** the list above comes from a skim of question labels, not a count. Before working open questions, go through the open questions (Part 3) of the 2023–2025 finals one by one: theme, how many times it appeared, points, typical wording. Drop topics out of the 2026 scope (#286: PCA/SVD, GLMs, Bayes nets…). Output: a ranked list of 5–8 derivations to master, written here.
- For agents: when helping with revision or lectures, rank content by its MCQ/TF yield (definitions, properties, true/false traps, small computations); flag the recurring cheap open-question derivations; deprioritize long proofs.

## Revision advice
- The exam is **theory-heavy** (lab 1 sheet explicitly warns about this): do the theory questions in every lab sheet, derive gradients/updates by hand.
- Work through 2023–2025 in exam conditions (they match the current syllabus best), then 2020–2022; older ones for extra derivation practice.
- The cheat sheet makes rote formula recall low-value: the revision app trains recognition (MC/TF, traps, mini-computations), not fill-in-the-blank (decision 2026-10-11, `revision/SPEC.md` §8.2).
- Build the A4 cheat sheet progressively from `docs/lectures/*.md` + `docs/glossary.md`.
- No negative marking ⇒ answer every MC/TF question.
- A sample exam for 2026 will be provided by the teaching team before the session (per info sheet) — add it here when it appears.

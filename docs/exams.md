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
- **Finals 2024 and 2025 are the two real-condition mocks** (student's decision, 2026-12-18; guard confirmed 2026-12-22): 2024 on 2027-01-05, 2025 on 2027-01-08 at 15:15. Until each is sat, never show, quote or use its content (rule: `docs/revision-plan.md` § How to use it). Their official cards are hidden in the revision app (2024: 39, 2025: 41), one toggle per year in Settings. Score 2025 without Q41 (PCA, out of scope).
- Revision-app usage as of 2026-12-18: 136 reviews on 51 cards (last 2026-11-14), ~540 cards still new. Revision plan: **`/Users/eliebsd/EPFL/Master/M1/S1/planning-revisions/planning.html` is the source of truth** (student, 2026-12-19; ML blocks detailed in `brief.md` § 3 next to it); how to use it: `docs/revision-plan.md`. Mocks: Final 2024 on 2027-01-05, Final 2025 on 2027-01-08 at 15:15.

## Current format (2019–2025, expected for Jan 2027)
- **180 min**, closed book, **one double-sided A4 cheat sheet** (hand-written or ≥ 11 pt in 2020 rules), no electronics. Held at SwissTech (STCC). Each student gets a different (shuffled) version. Booklet of 20 pages; answers only in the booklet; last 2 pages scrap.
- "This exam has many questions. We do not expect you to solve all of them even for the best grade."
- **Part 1 — Multiple choice:** exactly one correct answer (some "select all that apply"), **2 pts** correct / 0 otherwise (no negative points). 2025: Q1–Q28; 2024: Q1–Q25; 2023: Q1–Q12.
- **Part 2 — True/False:** **1.5 pts** correct / 0 otherwise. 2025: Q29–Q42; 2024: Q26–Q39; 2023: Q13–Q32.
- **Part 3 — Open questions:** 2–5 themed problems with sub-questions worth 1–8 pts each; "answer must be justified with all steps"; boxes are for graders. 2025: Q43–Q51 (≈38 pts: ridge bias 3, momentum variance 3, MLE 3, EM light bulbs 8, backprop/scaling 7, PPO 3, bias–variance 2, symmetric init 5, diffusion forward marginals 4). 2024: Q40–Q46 (convexity 3, logistic loss 3, kernels 1+4+2, ReLU nets implementing identity/max 4+6). 2023: Q33–Q42 (NN/GeLU, GMM/EM derivations, weighted objectives, diffusion score matching).
- Totals: **2025 = 28×2 + 14×1.5 + 38 = 115 pts**; **2024 = 25×2 + 14×1.5 + 23 = 94 pts** (open: 3+3+1+4+2+4+6).
- **Grading scale (Jaggi on Ed, seen 2026-11-28; exam grade before combining with projects):** 2025: 86.0 pts → 6.0, 55.0 pts → 4.0 (≈ 75 % / 48 % of 115); 2024: 76.5 pts → 6.0, 45.8 pts → 4.0 (≈ 81 % / 49 % of 94). If linear in between (assumption): ≈ 15.5 pts per grade point; 5.0 ≈ 61 % (2025) / 65 % (2024). "Average in projects is typically higher than in exam." Takeaway: ~50 % of the points for a 4, ~75–80 % for a 6; MC + T/F alone (71–77 pts) exceed the 4.0 threshold.
- **Scope (staff on Ed, 2026-11-26/12-02):** "all lecture (and exercise) materials can be exam materials" (#258, asked about the week-10 ethics/fairness lecture); coding questions are "unlikely but not impossible (see also old exams)" (#251). **Only this year's materials** are in scope (staff, #286, 2026-12-15): topics seen only in past finals (PCA/SVD/kernel PCA, exponential family/GLMs, Bayes nets/factor graphs, surrogate-loss calibration, Perceptron mistake bound) are out unless they appear in the 2026 slides/labs; Newton's method is in the 2026 slides (05b p24), so it stays in scope (checked 2026-12-19). Open as of 2026-12-17: which diffusion derivations of 13b must be reproduced (#291). The 11 PCA/SVD questions of past finals are marked `excluded` in `revision/content/exam-index.yaml` (2026-12-18). Staff answers 2026-12-12: the cheat sheet may be **typed or handwritten** (#266); marking vectors/matrices (arrow, underline) is **optional** (#274).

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
- **Open questions: target only the recurring derivations** (student's decision, 2026-12-17). Inventory done 2026-12-19: see § Open questions — inventory and ranked derivations below (8 derivations, ~10 h).
- For agents: when helping with revision or lectures, rank content by its MCQ/TF yield (definitions, properties, true/false traps, small computations); flag the recurring cheap open-question derivations; deprioritize long proofs.

## Student reviews (CourseFinder, read 2026-12-19)
32 comments + 31 study tips on coursefinder.ch (CS-433, overall 3.7/5, difficulty 3.7, workload 3.5), Dec 2022 → Sept 2026; the 2026 ones are from the 2025 edition (R. West). Student opinions, not official facts. Elie's view (2026-12-19): the change of professor does not really change the exam format or question types.
- **Length:** "extremely long, not expected to finish" (several 2026 tips); one 2026 tip counts **40 MCQs + 8 open proof problems in 3 h**. You are not supposed to answer everything even for the best grade → practise skipping a blocking question fast (do it in the two mocks).
- **Math-heavy:** ~60 % math overall, open questions "100 % math"; probability and statistics (conditional probabilities, expectations, marginalizing, PSD matrices), linear algebra, derivations. Since ~2024 "all maths, almost 0 CS" (vs older exams with a CS touch).
- **MCQ / TF:** hard and tricky but "always related to ML knowledge"; "the MCQ part is really doable but you need intuition on all chapters"; **"doing well at MCQ + TF is enough for a decent grade"** (2026 tip) = our strategy above. **No negative points** (2024 and 2026 tips; matches § Current format; one 2022 comment says the opposite, older and isolated).
- **Open part:** understand the derivations / proofs of the lectures, but "understanding every proof is overkill; be comfortable with the math involved" (2026).
- **Curve:** heavy grade adjustment every year ("grades boosted", "big curving"; 2023: average 4.82, ~12 of ~500 failed; one 2026 tip: "bump, not that huge, but most pass"). Don't panic if the exam feels bad.
- **Best preparation, unanimous:** **do all past exams / mocks, several times**; ungraded labs help little for the exam (theory exercises a bit); brush up probability and linear algebra gaps.

## Open questions — inventory and ranked derivations (ML-3, 2026-12-19)
Complete read of every open / derivation question of finals 2016–2025 and mock midterms 2014, 2015, 2017, 2018 (statements + solutions), checked against the 2026 slides (Ed #286: only 2026 material). **Finals 2024 and 2025 are blank mocks (2027-01-05, 2027-01-08): for them only the number of questions and points per theme is given, never wording, result or method.** Practice sources below never come from 2024/2025.
Slide references = **PDF pages** (decks 01–03, 11b, 13a, 13b print slide number = PDF page − 1; other decks print slide number = PDF page).

### Inventory by derivation type (in scope)
| Type | Questions outside 2024/2025 (exam Q, pts) | 2024 / 2025 | Recent load 2019–2025 | 2026 slides (PDF p.) |
|---|---|---|---|---|
| **A. Neural nets by hand** — what a net computes (linear activations collapse to a linear / logistic model, sigmoid ≈ step, ReLU ↔ piecewise linear, affine/convex or not), backprop through a small net, derivative of an activation | 2019 Q30 (4) · 2018 P17 (4) · 2023 Q33 (3), Q34 GeLU derivative (2) · mock 2014 ANN (forward eqs, #params, gradient of one weight) | 2024: 1 question (3 parts), 10 pts · 2025: 2 questions, 7 + 5 pts | **31 pts, 4 of 7 years** | 07b p18 (activations, GELU), p29–30 (sigmoid step), p41–45 (ReLU ↔ PWL); 08a p11–18 (backprop, δ recursion), p22 (He init) |
| **B. k-means** — assignment / update step from the objective, monotone decrease, finite convergence, not global | 2020 Q33 (3), Q34 (3), Q35 (2) · 2018 P20 (4, 1-D example) · 2016 IV (10, ℓ2-penalised centres; **no official solution**) | — | 8 pts, 1 of 7 | 10b p16–21 |
| **C. GMM / EM** — M-step updates (means, variances, mixing weights with a Lagrange multiplier), weighted data, mixtures of other models | 2023 Q35–37 (3 × 1), Q38 (1) · mock 2014 EM for a mixture of Bernoullis · mock 2015 mixture of linear regressions (15) · ex06 mixture of linear regressions | 2025: 1 question, 8 pts | 12 pts, 2 of 7 | 11a p8 (complete-data MLE), p13–15 (updates, soft EM), p24–32 (general EM, ELBO) |
| **D. Least squares / ridge** — normal equations, closed form, eigenvalue lifting (invertibility, stability), effect of λ on bias/variance, ridge = MAP | 2020 Q36 (1), Q37 (2), Q38 (2), Q39 (3) · 2016 III (10; **no official solution**) · mock 2014 weighted LS · mock 2015 Q2 multi-output ridge (5) · mock 2017 Q2 (20) · mock 2018 Q2 | 2025: 1 question, 3 pts | 11 pts, 2 of 7 | 03a p5–8; 03d p6–8 (closed form, lifting), p17–18 (MLE / MAP) |
| **E. Bias–variance, learning curves, model selection** | 2017 P22 (4, curves for two dataset sizes) = mock 2018 · 2018 P18 (4, k-NN train / LOO-CV error, 1-NN boundary) · 2017 P25 (2, accuracy on imbalanced data) | 2025: 1 question, 2 pts | 2 pts, 1 of 7 | 04b p15–28 (decomposition p19–22), p31 (learning curve), p32 (ridge); 04a p21–22 (CV) |
| **F. MLE / MAP** | 2019 Q29 (3, Poisson; part (c) exponential family only optional) · ex10 2 (Gaussian μ̂, σ̂², bias of σ̂²) · mock 2014 weighted LS Gaussian model | 2025: 1 question, 3 pts | 6 pts, 2 of 7 | 03c p3–11 (Gaussian → MSE, Laplace → MAE); 03d p17–18 |
| **G. Gradient / Hessian / convexity** — MSE, logistic, softmax, quadratic forms; convexity via Hessian psd or via operations that preserve convexity | 2023 Q33 (convexity part) · mock 2014 & mock 2015 Q4 multi-class LR (log-lik, gradient, convexity) · mock 2017 / 2018 ∇ exp(xᵀw) · ex03 T1a, T2 · ex06 convexity 1–5, softmax LR · ex10 1 | 2024: 2 questions, 6 pts | 6 pts (+ part of 2023 Q33), 1–2 of 7 | 01c p11–12; 02a p31, p39, p46–47; 03a p5–7; 05b p18–22 (Newton p24) |
| **H. Kernel validity** — closure proofs with an explicit feature map, Mercer (symmetric + psd), showing a function is not a kernel | 2018 P19 (4: sum, product, κ(f(x), f(x′)), f(x)f(x′)) · mock 2014 (xᵀy)² · mock 2015 Q1 (1 + a xᵀy)² (5) · ex07 P1 | 2024: 1 question (3 parts), 7 pts | 7 pts, 1 of 7 | 07a p14–16 (feature maps), p18–20 (sum, product proofs), p21 (Mercer) |
| **I. Diffusion** — forward marginal, X_T → N(0, I), denoising score matching, noise prediction | 2023 Q39 (1), Q40 (1), Q41 (3, DSM derivation), Q42 (1) | 2025: 1 question, 4 pts | 10 pts, 2 of 7 | 13b p14–19 (forward with constant α, Xₜ | X₀, reverse mean via score, DSM, noise prediction) |
| **J. Optimizer EMA / small variance computations** (momentum unrolling, He-init variance) | ex08 P2 (He init), P3 (Adam vs SGDM, constant gradient) — no past-exam open question outside 2025 | 2025: 1 question, 3 pts | 3 pts, 1 of 7 | 02a p26 (SGD with momentum m⁽ᵗ⁺¹⁾ = β₁m⁽ᵗ⁾ + (1 − β₁)g), p27 (Adam); 08a p22 |
| **K. Bayes classifier / Bayes risk** — why 0-1 loss is hard, E[Y | X], Bayes risk E[min(η, 1 − η)] | 2022 Q36 (1), Q37 (1), Q38 (2), Q39 (2) | — | 6 pts, 1 of 7 | 05a p24–27; 06b p31–33 |
| **L. Policy gradient / PPO in words** | — | 2025: 1 question, 3 pts | 3 pts, 1 of 7 | 12b p36–38, **marked "optional material" on the slides** |
| **M. Matrix factorization with biases** — closed-form bias, joint (non-)convexity via a 2×2 Hessian, cold start | 2016 V (20: 5 + 10 + 2.5 + 2.5) | — | 0 | 11b p5–14 ("jointly convex?" p6, SGD p10–12, ALS p13–14); cold start not in the 2026 slides |
| **N. Subgradient of the MAE** | 2016 II (5) · mock 2017 Q1 (20) · mock 2018 Q1 · ex02 6a | — | 0 | 02a p32–35 ("see Exercise Sheet 2", p34) |

### Out of scope (not in the 2026 slides, checked by keyword search of all 2026 decks)
| Topic | Questions | Reason |
|---|---|---|
| PCA / SVD / kernel PCA | 2021 Q35–39 (6) · 2020 Q40–46 (12) · 2017 P24 (4) · mock 2014 PCA for count data | PCA only mentioned in passing (07a, 09a p45, 10b); no derivation in 2026 |
| Perceptron mistake bound | 2021 Q40–49 (17; Q40 bias trick 1 pt is generic) | "Perceptron" appears only as a neuron / MLP name (01a p19, 07b p7–8, 09a p15) |
| Surrogate-loss calibration | 2022 Q40–56 (27) + Q53 bonus (3) | 05a p28 only says the 0-1 risk can be bounded by the ϕ-risk; no calibration theory |
| Bayes nets / belief propagation | 2019 Q28 (4) · mock 2014 Bayes nets / BP | absent from 2026 decks |
| Exponential family / GLM | 2017 P23 (4) · mock 2018 Poisson in exp. family · mock 2014 Poisson regression (log-lik / Hessian / convexity parts usable as MLE + convexity practice) · 2019 Q29(c) | absent from 2026 decks |
| Naive Bayes, Bayesian linear regression, proportional hazards | mock 2014 · mock 2014 · mock 2015 Q5 (5), mock 2017 Q3 (20) | models absent from 2026 decks ("Bayesian" only on 01c p9, 03d p13); the hazard problems are plain MLE + gradient technique, usable only as extra practice |

**Corrections to earlier notes:** Newton's method **is** in the 2026 slides (05b p24) and ex05 Ex 3, so it is not out of scope (§ Current format corrected). 2022 Q36–39 (Bayes classifier) are in scope.
**Gaps in `revision/content/exam-index.yaml`** (open entries): 2022 Q53 (bonus, surrogate calibration, out of scope) missing; mock 2014 has only 4 entries, missing Bayesian linear regression, PCA for count data, Naive Bayes, kernels, ANN, Bayes nets / BP. Not fixed (index edit left to a revision-app session).
**Additional / optional slides (checked in the 2026 PDFs, 2026-12-21):** the "Additional notes" sections of 01b (PDF p15–20) and 02a (p51–56) say **"(Not exam material)"** on their divider. 03a (p14–15, solving linear systems) and 03d (p13–19: other regularizers, constrained view, Bayesian/MAP reading) are tagged "Additional notes" **without** that mention; 12b p36–38 (policy gradient) and 13b p27–38 say "optional material". Their exam status is unclear (Final 2022 Q5, lasso ↔ Laplace prior, is the 03d Bayesian reading); Asked on Ed: #305 (Elie, status of the "additional notes") and #306 (Hoeffding proofs in 04a): TODO — staff answer not yet published (as of 2026-12-27). **Measured weight (2026-12-27): at most 4 of the 284 official MCQ/TF questions rely on these slides, and 11 of the 590 app cards** ⇒ low priority until the staff answers. Hoeffding's inequality itself is in the main 04a slides and stays in scope; only its proof (04a p23–27) is bonus.
**Ed:** #286 (staff, 2026-12-16) only 2026 material; #291 (which diffusion derivations of 13b to reproduce) still unanswered as of 2026-12-27; #203 ("closure results can be used without proof") is a student answer, not staff.

### Ranked derivations to master
Score = average open points per exam 2019–2025 (incl. 2024/2025 counts) ÷ learning time for Elie (weak at hand calculations, neural nets, weeks 11–13 ⇒ longer times there). Probabilities are not known; the 7-year average is the stand-in. Times include one worked statement + one twin.
| Rank | Derivation (one-sentence skill) | Evidence | Learn from (with solution) | Twins | Time | Score |
|---|---|---|---|---|---|---|
| 1 | **Neural nets by hand** (A): compute what a small net outputs (linear activations ⇒ linear / logistic model, sigmoid with large weights ≈ step, ReLU combinations = given piecewise-linear function) and backpropagate one gradient through it with the δ recursion. | 31 pts, 4 of 7 years | 2019 Q30 + slides 07b p41–45, 08a p11–18 | 2018 P17 (sigmoid step) · 2023 Q33–34 · mock 2014 ANN · ex07 P2 (∂H/∂x = z − y) | 2 h 15 | 2.0 |
| 2 | **Ridge closed form and λ** (D + E): derive (XᵀX + λ′I)⁻¹Xᵀy (λ′ = 2Nλ, 03d p6), show the eigenvalues are lifted by λ' (invertible, stable), and say how bias and variance move with λ. | 13 pts, 2 of 7 + 4 mocks | 2020 Q36–39 + 03d p6–8 | mock 2017 Q2 (multi-output ridge) · 2017 P22 (curves) · mock 2015 Q2 | 1 h | 1.9 |
| 3 | **k-means and EM M-step** (B + C): derive each k-means step from the objective and why it converges (not globally); derive the GMM M-step (weighted means, variances, π with a Lagrange multiplier). | 20 pts, 3 of 7 | 2020 Q33–35 + 10b p16–20; 2023 Q35–38 + 11a p13–15 | 2018 P20 · mock 2014 EM Bernoulli mixture · ex06 mixture of linear regressions | 2 h | 1.4 |
| 4 | **Diffusion forward process** (I): get Xₜ | X₀ ~ N(αᵗX₀, (1 − α²ᵗ)I) by unrolling one step, X_T → N(0, I), and the noise-prediction form of DSM. | 10 pts, 2 of 7 (uncertain: #291 unanswered) | 2023 Q39–42 + 13b p15–19 | unroll the forward step yourself from 13b p15 (only one past statement outside 2024/2025 exists) | 1 h | 1.4 |
| 5 | **MLE / MAP** (F): write the log-likelihood, set its derivative to zero, check the bias of the estimator; ridge = MAP with a Gaussian prior. | 6 pts, 2 of 7 | ex10 2 (Gaussian μ̂, σ̂², E[σ̂²] = (N − 1)σ²/N) | 2019 Q29 (Poisson) · 03d p17–18 (LS as MLE, ridge as MAP) | 45 min | 1.1 |
| 6 | **Kernel validity** (H): prove validity by building a feature map (sum, product, positive scaling, polynomial, limit) and disprove it with a Gram matrix that is not psd. | 7 pts, 1 of 7 + 2018 + 2 mocks | ex07 P1 + 07a p18–21 | 2018 P19 · mock 2015 Q1 · mock 2014 kernel | 1 h | 1.0 |
| 7 | **EMA / variance computations** (J): unroll a momentum / Adam moving average as a weighted sum of past gradients and compute a variance with independence. | 3 pts, 1 of 7 | ex08 P3 (constant gradient) | ex08 P2 (He init, Var[y] = dσ²/2) | 30 min | 0.9 |
| 8 | **Gradient, Hessian, convexity** (G): gradient and Hessian of MSE / logistic / quadratic forms, convexity via Hessian psd or via preserving operations. Lowest score but scheduled first: prerequisite for 2, 5, 6 and high MCQ/TF yield. | 6 pts, 1–2 of 7 + 4 mocks | ex06 extra theory convexity 1–5 + ex10 1 + 05b p18–22 | ex03 T1a, T2 · mock 2015 Q4 or ex06 softmax LR | 1 h 15 | 0.7 |

Total ≈ 9 h 45 of learning + ≈ 2 h of timed consolidation = the four ML-9 slots (2027-01-02, 01-03, 01-06, 01-07; in `planning.html` as derivations 1/4 to 4/4).
Not retained: K Bayes risk (6 pts, one year; good bonus if time), L PPO (optional material), M matrix factorization (2016 only, cold start absent), N MAE subgradient (no open question since 2016).

## Revision advice
- The exam is **theory-heavy** (lab 1 sheet explicitly warns about this): do the theory questions in every lab sheet, derive gradients/updates by hand.
- **2024 and 2025 = the two mocks in exam conditions, on their planned day only.** Practice before that: 2019–2023 (same format, 2023 first), then 2016–2018 for extra derivations.
- The cheat sheet makes rote formula recall low-value: the revision app trains recognition (MC/TF, traps, mini-computations), not fill-in-the-blank (decision 2026-10-11, `revision/SPEC.md` §8.2).
- Build the A4 cheat sheet progressively from `docs/lectures/*.md` + `docs/glossary.md`.
- No negative marking ⇒ answer every MC/TF question.
- A sample exam for 2026 will be provided by the teaching team before the session (per info sheet) — add it here when it appears.

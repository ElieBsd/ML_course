# Lecture 11 — Expectation-Maximization (EM); Matrix Factorizations

> ⚠ **Mock-exam guard:** some lines below cite finals **2024** (closed until 2027-01-05) and **2025** (closed until 2027-01-08). Skip them until the mock is sat (`docs/revision-plan.md`).

Sources (lecturer **Martin Jaggi**; pulled 2026-11-28, sheet written 2026-12-03):
- §A `lectures/11/lecture11a.pdf` (36 p., Tue 2026-11-24) — GMM recap, MLE with latent variables, hard EM (↔ K-means), soft EM for GMMs, EM vs K-means, anomaly detection, general EM (ELBO / KL decomposition, coordinate ascent), convergence, choosing K, initialization
- §B `lectures/11/lecture11b.pdf` (15 p., Wed 2026-11-25, credits M. E. Khan) — matrix factorization for recommender systems (Netflix prize): objective, regularization, SGD, ALS

Semester **week 11** (11-24/25). Lab 11 (Thu 2026-11-26) = **recommender on MovieLens 100k: baselines, MF by SGD and ALS** → matches 11b (solution pulled 2026-12-03). Lab 10 (K-means) and the GMM part of 10b are the prerequisites for 11a. The same MF reappears in 12a (GloVe word vectors).

**Slide numbering:**
- **11a:** no printed numbers → **"slide N" = PDF page N** (title = p. 1).
- **11b:** printed number = **PDF page − 1** (title unnumbered, p. 2 prints "1") → for 11b, **printed slide N = PDF page N+1**. This sheet cites **PDF pages** for both decks.

**Annotated version:** Jaggi lectures → `*_annotated.pdf` could come but none published (as of 2026-12-03). **Proxy:** 2025 decks (taught by R. West, same content): `git show '48f3822^:lectures/11/lecture11a_annotated.pdf'` (38 p.) and `…/lecture11b_annotated.pdf` (7 p., two-column format). Notes from them are marked *(2025 ann.)*.
- Page map 11a: **p. 1–2 = 2025 p. 1–2**; **p. 3 = 2025 p. 3–4** (build-up merged); **p. N = 2025 p. N+1 for 4 ≤ N ≤ 16**; 2025 p. 17–18 (two Old Faithful EM pages) → 2026 p. 16; **p. N = 2025 p. N+2 for 17 ≤ N ≤ 36**. Content identical (text check 2026-12-03).
- Page map 11b: same content as the 2025 deck, re-laid out (7 → 15 p.). 2025 p. 2 = 2026 p. 2–5; p. 3 = p. 6–9; p. 4 = p. 10–11 (+ SGD step p. 12, new layout); p. 5–6 = p. 13–14 (ALS); p. 7 = p. 15.

11a math is in the PDF text layer (glyphs partly broken, checked against renders); 11b formulas are images (read from renders).

## §A Expectation-Maximization (11a)
- **GMM recap (p. 2–4):** choose component **z ∈ {1..K} with p(z = k) = πₖ**, then **x | z = k ∼ 𝒩(μₖ, Σₖ)**, density (2π)^{−D/2}|Σₖ|^{−1/2} exp(−½(x − μₖ)ᵀΣₖ⁻¹(x − μₖ)). Marginal **p(x) = Σₖ πₖ 𝒩(x | μₖ, Σₖ)** (mixing proportions πₖ). **z is latent** (never observed): introduced only because it makes p(x) a simple parametric form. p. 4: samples of the joint p(x, z) (coloured by z) vs the marginal p(x).
- **MLE with latent variables (p. 5–6):** **log p(𝒟 | θ) = Σₙ log p(xₙ | θ) = Σₙ log Σ_{zₙ} p(zₙ | θ) p(xₙ | zₙ, θ)** — the **sum inside the log** makes the optimization hard. EM is designed for cases where, **had we known z, the MLE would be tractable**.
- **GMM objective (p. 7):** max_θ Σₙ log Σₖ πₖ 𝒩(xₙ | μₖ, Σₖ) is **non-convex**, has **no unique optimum** (any permutation of the K clusters), is **unbounded** (see p. 33), can be attacked by black-box optimizers; focus = EM.
- **With labels (p. 8):** complete data 𝒟_c = {(xₙ, zₙ)}: **ℒ_c(θ | 𝒟_c) = Σₙ log(π_{zₙ} 𝒩(xₙ | μ_{zₙ}, Σ_{zₙ}))** — "convex!" (concave in the natural parametrization; *2025 ann.:* πₖ = e^{αₖ}/Σ e^{αₖ'}). Closed form: **π̂ₖ = (1/N) Σₙ 1{zₙ = k}**, **μ̂ₖ = Σₙ 1{zₙ = k} xₙ / Σₙ 1{zₙ = k}**, **Σ̂ₖ = Σₙ 1{zₙ = k}(xₙ − μ̂ₖ)(xₙ − μ̂ₖ)ᵀ / Σₙ 1{zₙ = k}** (fraction, mean, covariance of each class).
- **Hard EM (p. 9):** init θ⁽⁰⁾ = {πₖ, μₖ, Σₖ}. **E-step:** zₙ⁽ᵗ⁾ = argmax_z p(z | xₙ, θ⁽ᵗ⁻¹⁾) = **argmax_z π_z 𝒩(xₙ | μ_z, Σ_z)** (Bayes' rule, p(xₙ) does not depend on z) → complete labelled data 𝒟_c⁽ᵗ⁾. **M-step:** θ⁽ᵗ⁾ = MLE on 𝒟_c⁽ᵗ⁾ (closed form of p. 8).
- **Hard EM ⊃ K-means (p. 10):** K-means = hard EM optimizing only the means with **fixed uniform πₖ = 1/K** and **fixed identical spherical Σₖ = σ²I**: E-step argmaxₖ exp(−‖xₙ − μₖ‖²/2σ²) = **argminₖ ‖xₙ − μₖ‖²**; M-step argmin Σₙ‖xₙ − μ_{zₙ}‖² ⇒ **μₖ = mean of the points assigned to k**.
- **Hard EM vs K-means (p. 11):** hard EM handles clusters of **different shapes and sizes** (free Σₖ, πₖ), but like K-means it gives **fixed labels even when the model is uncertain**.
- **Posterior / responsibilities (p. 12):** **qₖ(xₙ) = p(zₙ = k | xₙ, θ) = πₖ 𝒩(xₙ | μₖ, Σₖ) / Σⱼ πⱼ 𝒩(xₙ | μⱼ, Σⱼ)** (Bayes; denominator = marginal p(xₙ)) = **soft assignment**, captures uncertainty.
- **Coupled stationarity equations (p. 13–14):** the MLE satisfies **πₖ* = (1/N) Σₙ qₖ(xₙ)**, **μₖ* = Σₙ qₖ(xₙ) xₙ / Σₙ qₖ(xₙ)**, **Σₖ* = Σₙ qₖ(xₙ)(xₙ − μₖ*)(xₙ − μₖ*)ᵀ / Σₙ qₖ(xₙ)** — but qₖ depends on (π*, μ*, Σ*): **chicken-and-egg, coupled**. Proof (p. 14): ∂ℓ/∂μₖ = Σₙ [πₖ / Σⱼ πⱼ𝒩(xₙ|μⱼ,Σⱼ)] ∂𝒩(xₙ|μₖ,Σₖ)/∂μₖ = Σₙ qₖ(xₙ) Σₖ⁻¹(xₙ − μₖ) = 0 ⇒ μₖ*.
- **Soft EM for GMMs (p. 15):** **E-step:** qₖ⁽ᵗ⁾(xₙ) = p(zₙ = k | xₙ, θ⁽ᵗ⁻¹⁾) (formula p. 12 with old parameters). **M-step:** the p. 13 formulas with qₖ⁽ᵗ⁾ fixed: πₖ⁽ᵗ⁾ = (1/N)Σₙqₖ⁽ᵗ⁾(xₙ), μₖ⁽ᵗ⁾ = Σₙqₖ⁽ᵗ⁾xₙ/Σₙqₖ⁽ᵗ⁾, Σₖ⁽ᵗ⁾ = Σₙqₖ⁽ᵗ⁾(xₙ − μₖ⁽ᵗ⁾)(xₙ − μₖ⁽ᵗ⁾)ᵀ/Σₙqₖ⁽ᵗ⁾ (= weighted versions of the p. 8 closed forms: EM breaks the coupling by alternating). **Iteration cost O(NKD³)** (D³ from inverting/determinant of each Σₖ). p. 16–17: Old Faithful animation.
- **EM vs K-means (p. 18–21):** EM needs **more iterations**, each **more expensive (O(NKD³) vs O(NKD))**; **K-means often used to initialize EM**; EM wins on **anisotropic clusters, unequal variances, uneven cluster sizes** (pictures p. 19–21). EM = more flexible but slower.
- **Anomaly detection (p. 22):** after fitting, compute p(x) = Σₖ πₖ𝒩(x | μₖ, Σₖ) for a new x; **p(x) ≤ τ ⇒ anomaly** (density estimation use of GMMs).
- **General EM (p. 24):** observed x, latent z, model p(x, z | θ); maximize **ℒ(θ) = log p(X | θ) = log Σ_Z p(X, Z | θ) = Σₙ log Σ_{zₙ} p(xₙ, zₙ | θ)**. Applications: GMM, HMM, …
- **Decomposition (p. 25–26):** for any distribution **q(Z)** (q ≥ 0, Σ q = 1, independent of θ):
  **ℒ(θ) = ℒ(q, θ) + KL(q ‖ p(Z | X, θ))**, with **ℒ(q, θ) := Σ_Z q(Z) log [p(X, Z | θ) / q(Z)]** and **KL(q‖p) := Σ_Z q(Z) log [q(Z) / p(Z | X, θ)]**.
  (Derivation: ℒ(θ) = Σ_Z q(Z) log p(X|θ), multiply and divide by p(Z|X,θ)q(Z), use p(X|θ)p(Z|X,θ) = p(X,Z|θ).) **KL ≥ 0, = 0 iff q = p** ⇒ **ℒ(θ) ≥ ℒ(q, θ) ∀q** (lower bound, = ELBO), **equality iff q(Z) = p(Z | X, θ)**.
- **EM = coordinate ascent on ℒ(q, θ) (p. 27):** **E-step q⁽ᵗ⁺¹⁾ = argmax_q ℒ(q, θ⁽ᵗ⁾)**, **M-step θ⁽ᵗ⁺¹⁾ = argmax_θ ℒ(q⁽ᵗ⁺¹⁾, θ)**.
- **E-step (p. 28):** ℒ(q, θ⁽ᵗ⁾) = log p(X | θ⁽ᵗ⁾) − KL(q ‖ p(Z | X, θ⁽ᵗ⁾)); first term independent of q ⇒ maximized at **q⁽ᵗ⁺¹⁾ = p(Z | X, θ⁽ᵗ⁾)** (the posterior) ⇒ bound **tight at θ⁽ᵗ⁾: ℒ(θ⁽ᵗ⁾) = ℒ(q⁽ᵗ⁺¹⁾, θ⁽ᵗ⁾)**.
- **M-step (p. 29):** **ℒ(q, θ) = 𝔼_{Z∼q}[log p(X, Z | θ)] + H(q)**, entropy H(q) independent of θ ⇒ M-step = **maximize the expected complete log-likelihood**. p. 30: picture — E-step builds a lower bound touching ℒ at θ⁽ᵗ⁾, M-step moves to its max θ⁽ᵗ⁺¹⁾.
- **EM recipe (p. 31):** goal: max the **incomplete** likelihood ℒ(θ) = log p(X | θ) via its lower bound. **E-step:** compute p(Z | X, θ⁽ᵗ⁾); write the **complete** log-likelihood log p(X, Z | θ); take its conditional expectation **Q(θ; θ⁽ᵗ⁾) = 𝔼_Z[log p(X, Z | θ) | X, θ⁽ᵗ⁾]**. **M-step:** **θ⁽ᵗ⁺¹⁾ = argmax_θ 𝔼_Z[log p(X, Z | θ) | X, θ⁽ᵗ⁾]**.
- **Convergence (p. 32):** **ascent algorithm: ℒ(θ⁽ᵗ⁾) ≤ ℒ(θ⁽ᵗ⁺¹⁾)** (ℒ(θ⁽ᵗ⁺¹⁾) ≥ ℒ(q⁽ᵗ⁺¹⁾, θ⁽ᵗ⁺¹⁾) ≥ ℒ(q⁽ᵗ⁺¹⁾, θ⁽ᵗ⁾) = ℒ(θ⁽ᵗ⁾)); log-likelihoods converge (under conditions) to a **stationary point, not a global max** (non-convex) → as for K-means, **restart several times, keep the highest likelihood**.
- **Choosing K (p. 33–34):** K = N with μₙ = xₙ and **Σₙ → 0 ⇒ ℒ(θ) → ∞** (objective unbounded, overfitting, bad test log-likelihood). **Select K by cross-validation on the held-out log-likelihood** — **not possible for K-means** (its cost always decreases with K, no probabilistic score).
- **Initialization (p. 35):** πₖ uniform; μₖ random or **K-means++**; Σₖ = diag(σ₁², …, σ_D²) from per-feature empirical variances σⱼ² = (1/N)Σₙ(xₙ[j] − x̄ⱼ)².
- **Recap (p. 36):** GMMs for clustering, density estimation, anomaly detection, more flexible than K-means. EM for latent-variable models: **E-step = posterior of the latents = expected complete log-likelihood = max ℒ(q, θ) over q**; **M-step = maximize expected complete log-likelihood = max ℒ(q, θ) over θ**.

## §B Matrix factorizations (11b) — PDF pages
- **Motivation (p. 2):** **Netflix prize**: predict users' ratings of movies from their other ratings; MF = best single method. *(2025 ann.:* ≈ 99 % of the matrix missing.)
- **Data (p. 3):** items (movies) d = 1..D, users n = 1..N, **X ∈ ℝ^{D×N}, x_dn = rating of user n for item d**; most entries missing, task = predict them (**matrix completion**).
- **Model (p. 4):** **X ≈ WZᵀ**; each rating explained by the inner product **w_dᵀz_n** of an item feature vector and a user feature vector.
- **Objective (p. 5):** **min_{W,Z} ℒ(W, Z) := ½ Σ_{(d,n)∈Ω} [x_dn − (WZᵀ)_dn]²**, **W ∈ ℝ^{D×K}, Z ∈ ℝ^{N×K}, K ≪ D, N** (tall); **Ω ⊆ [D] × [N] = observed ratings** (loss only on observed entries, no imputation).
- **Questions (p. 6):** rows of W = item representations, rows of Z = user representations. **Jointly convex in (W, Z)? No** (convex in W for fixed Z and vice versa; f(w, z) = (x − wz)² already non-convex). **Identifiable? No**: W' = WQ, Z' = ZQ⁻ᵀ (e.g. Q orthogonal, or W' = cW, Z' = Z/c) give the same WZᵀ *(2025 ann.)*. **Side information? Yes** (extra features of users/items).
- **Choosing K (p. 7–8):** K = number of **latent features** (Koren, Bell, Volinsky 2009: learned factors separate e.g. "geared towards females/males", "serious/escapist"). As for K-means/GMMs, **large K facilitates overfitting** (*2025 ann.:* K = N gives X = X·I, exact fit).
- **Regularization (p. 9):** **½ Σ_Ω [x_dn − (WZᵀ)_dn]² + (λ_w/2)‖W‖²_Frob + (λ_z/2)‖Z‖²_Frob**, λ_w, λ_z > 0 (*2025 ann.:* related to nuclear-norm regularization). It fights overfitting; it does **not** make the problem convex.
- **SGD (p. 10–12):** objective = sum of |Ω| terms f_{d,n} = ½[x_dn − (WZᵀ)_dn]². Gradient of one term: **∂f_{d,n}/∂w_{d',k} = −[x_dn − (WZᵀ)_dn] z_{n,k} if d' = d, else 0**; **∂f_{d,n}/∂z_{n',k} = −[x_dn − (WZᵀ)_dn] w_{d,k} if n' = n, else 0**. Only **row d of W and row n of Z** change: **e := x_dn − w_dᵀz_n; w_d ← w_d + γ e z_n; z_n ← z_n + γ e w_d** (both from the vectors **before** the step). **Cost per sampled rating O(K)**, independent of D, N, |Ω|. (With regularization add −γλ_w w_d, −γλ_z z_n; lab 11 uses weight decay.)
- **ALS (p. 13):** first assume **no missing entries** (Ω = [D] × [N]): cost = ½‖X − WZᵀ‖²_Frob. **Coordinate descent**: minimize w.r.t. Z for fixed W, then w.r.t. W for fixed Z (each = a **ridge regression**, convex with closed form).
- **ALS updates (p. 14):** **Zᵀ := (WᵀW + λ_z I_K)⁻¹WᵀX**, **Wᵀ := (ZᵀZ + λ_w I_K)⁻¹ZᵀXᵀ**. Complexity: only a **K × K** inverse, but forming WᵀX costs O(DNK) per sweep → expensive when D, N large (exploit sparsity / parallelize over users and items).
- **ALS with missing entries (p. 15):** cost restricted to Ω; derive by setting the gradient for each row to zero: each user n solves its own ridge problem on the items it rated, **zₙ = (Σ_{d∈Ωₙ} w_d w_dᵀ + λ_z I_K)⁻¹ Σ_{d∈Ωₙ} x_dn w_d** (and symmetrically for each w_d over the users who rated d) *(derivation, not on the slide)*.
- *(2025 ann., last page)* **Unifying view X ≈ WZᵀ:** K-means = X ≈ MZᵀ with Z one-hot; SVD/PCA = X ≈ UVᵀ with UᵀU = VᵀV = I; topic models = X ≈ ABᵀ with non-negative rows summing to 1.

## Notation
- 11a: z (zₙ) latent cluster variable, πₖ mixing proportions, θ = {πₖ, μₖ, Σₖ}, qₖ(xₙ) = p(zₙ = k | xₙ, θ) responsibilities, 𝒟_c complete data, ℒ_c complete log-likelihood, ℒ(θ) = log p(X | θ) incomplete log-likelihood, ℒ(q, θ) lower bound (ELBO), KL(q‖p), H(q) entropy, Q(θ; θ⁽ᵗ⁾) = expected complete log-likelihood, τ anomaly threshold. ⚠ Σₖ = covariance vs Σ = sum; K = #components.
- 11b: X ∈ ℝ^{D×N} (**rows = items, columns = users**, ⚠ not samples × features), W ∈ ℝ^{D×K} items, Z ∈ ℝ^{N×K} users, w_d / z_n their rows, Ω observed entries, λ_w, λ_z, γ step size, e residual.

## Exam-relevant points / pitfalls
- **EM monotonicity:** each (soft) EM iteration **never decreases** the observed-data log-likelihood; converges to a **local optimum / stationary point** (non-convex) → restarts. 2025 Q20 (find the FALSE statement): monotone ✓, non-convex ✓, semi-supervised GMM via EM ✓ (fix labelled z's); **"hard EM is better than soft EM for overlapping clusters" is FALSE** (soft assignments model the overlap).
- **K-means = hard EM** with πₖ = 1/K, Σₖ = σ²I. K-means = MF min ‖Xᵀ − MZᵀ‖²_F with **zₙₖ ∈ {0, 1}**, Σₖ zₙₖ = 1 (2017: **yes**); ⚠ 2016 Q13: same with **real-valued** zₙₖ ∈ ℝ → **no** (z must be 0/1).
- **Choose K for GMMs by held-out log-likelihood (CV)**; training likelihood → ∞ as Σ → 0 (unbounded objective). K-means cost decreases monotonically in K (2025 Q19: R(C*) decreases with K, 0 at K = n).
- **EM by hand** is a classic: 2024 Q12–13 (mixture of two **exponentials**: complete likelihood Πᵢ(π₀λ₀e^{−λ₀xᵢ})^{1−zᵢ}(π₁λ₁e^{−λ₁xᵢ})^{zᵢ}; M-step **λ₀ = Σᵢ q₀(xᵢ) / Σᵢ xᵢ q₀(xᵢ)**); 2025 Q46 (8 pts open: **censored light bulbs**, exponential lifetimes, E[Z | Z > t] = t + θ' by memorylessness, E[Z | Z ≤ t] = θ' − te^{−t/θ'}/(1 − e^{−t/θ'}), Q(θ, θ') linear in Z → plug in expectations). Recipe: **write complete log-lik → replace latent terms by their posterior expectations (E) → set derivative to 0 (M)**.
- **MF objective is not jointly convex**, even with Frobenius regularization (2018 Q15, 2020 Q17, 2024 Q16); regularization = **against overfitting**, not for convexity or sparsity (ℓ₂ ≠ sparsity). Loss only over Ω, **no need to fill missing entries** (2024 Q16).
- **Not identifiable** (W Q, Z Q⁻ᵀ).
- **SGD step cost O(K), independent of D, N and |Ω|; touches only one row of W and one row of Z** (2018 Q15: "SGD changes all entries" ✗, "SGD cost depends on #observed entries" ✗; 2016 Q17: ALS costlier per iteration than SGD ✓, SGD cost independent of D, N ✓).
- **ALS alternates between user embeddings and item embeddings** (2021 Q18), each step a **closed-form ridge/least-squares** problem (2025 Q21); works **with missing entries** too.
- 2018 Q15 also: for K = min(N, D) an exact solution exists for any Ω ✓; full observations ⇒ solvable by **SVD** ✓.
- 2022 Q22: if two disjoint user groups rate disjoint item sets, training one big model or two small ones with SGD gives **the same** feature vectors (block-separable problem).
- 2020 Q17: a **new item** can be added with a few SGD steps on its ratings (no retraining from scratch); K ≤ min(D, N).

## Not exam material
- Exact Netflix-prize details, factor-plot illustrations (11b p. 7), Old Faithful animation (11a p. 16–17).

## Exercises mentioned
- 11b p. 14: "What is the computational complexity [of ALS]? How can you decrease it when N, D are large?"; p. 15: derive ALS with missing entries (hint: gradient per group of variables = 0).
- Lab 11 (2026-11-26): MovieLens 100k baselines, MF via SGD (test MSE < 1.0) and ALS (`labs/ex11/`). Lab 10 (K-means) as warm-up for EM.

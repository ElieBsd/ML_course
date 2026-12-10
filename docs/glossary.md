# Glossary & notation (CS-433 conventions)

Extend this file whenever a lecture introduces new notation. Conventions follow the course slides/labs/exams.

## Data & model
| Symbol | Meaning |
|---|---|
| N | number of training examples (data size); n indexes examples (1…N). Labs often use `n`/`num_samples`. |
| D | input dimensionality (number of features); d also used (labs, exams). |
| xₙ ∈ ℝ^D | input (feature) vector of example n. Also called features, covariates, predictors, regressors, independent/explanatory variables. |
| yₙ ∈ ℝ (regression) / label (classification) | output of example n. Also target, label, response, outcome, dependent variable, regressand. |
| X ∈ ℝ^{N×D} | data matrix, **rows = samples, columns = features**. `X[n]` = xₙᵀ. |
| y ∈ ℝ^N | output vector. |
| w ∈ ℝ^D | weights / parameters of the model. w★ = optimal weights. w^(t) = iterate at step t. |
| w₀ | offset / bias / intercept term. |
| x̃ₙ = [1, xₙ], w̃ = [w₀, w] | augmented input/weights including the offset (tilde notation). |
| f(x) = xᵀw (+ w₀) | linear model. Univariate: y ≈ w₀ + w₁x. |
| e = y − Xw ∈ ℝ^N | error / residual vector, eₙ = yₙ − xₙᵀw. |
| D = {(xₙ, yₙ)}ₙ | dataset (script D in slides). |
| θ | generic parameters of a probabilistic model, e.g. θ = (μ, Σ) for a Gaussian. |
| μ ∈ ℝ^d, Σ ∈ ℝ^{d×d} | mean and covariance matrix of a multivariate Gaussian: p(x|μ,Σ) = (2π)^{−d/2}|Σ|^{−1/2} exp(−½(x−μ)ᵀΣ⁻¹(x−μ)). |
| p > n | statistics name for the over-parameterized regime D > N. |

## Loss / optimization
| Symbol | Meaning |
|---|---|
| L(w) | loss = cost = energy = training objective. ℒ also used. |
| Lₙ(w) | loss contributed by example n; L = (1/N) Σ Lₙ. |
| MSE | mean squared error. **Labs / Project 1 / optimization lecture: L(w) = 1/(2N) Σₙ (yₙ − xₙᵀw)²** (½ so that ∇L = −(1/N)Xᵀe, Hessian (1/N)XᵀX). Loss-functions lecture slide 5 writes it **without the ½** (1/N). Same minimizer. |
| MAE | mean absolute error, L(w) = (1/N) Σₙ |yₙ − xₙᵀw|. Subgradient −(1/N)Xᵀsign(e). |
| Huber loss | quadratic for |e| ≤ δ, linear beyond; convex, differentiable, robust. |
| Tukey's bisquare | non-convex robust loss. |
| γ | step-size / learning rate. γ^(t): schedule. |
| GD | gradient descent: w^(t+1) = w^(t) − γ∇L(w^(t)); O(ND) per step for linear MSE. |
| SGD | stochastic gradient descent: same with ∇Lₙ for random n; O(D) per step; unbiased: 𝔼ₙ∇Lₙ = ∇L. |
| Mini-batch B ⊆ [N] | g = (1/|B|) Σ_{n∈B} ∇Lₙ. |B| = N ⇒ batch GD. |
| [N] | {1, …, N}. |
| Momentum, Adam, Adagrad, SignSGD, Muon, AdamW | SGD variants (see `docs/lectures/02-optimization.md`). |
| ∇L(w) | gradient (vector of partial derivatives). ∇²L(w): Hessian. ≻ 0 positive definite, ⪰ 0 PSD. |
| Subgradient g | L(u) ≥ L(w) + gᵀ(u − w) ∀u. |
| Convex function | h(λu + (1−λ)v) ≤ λh(u) + (1−λ)h(v). Strictly convex ⇒ unique global min. |
| Convex set C | θu + (1−θ)v ∈ C for u, v ∈ C, θ ∈ [0,1]. |
| P_C(w) | projection onto C. Projected GD: w^(t+1) = P_C(w^(t) − γ∇L). |
| Critical point | ∇L(w) = 0. |
| Robbins–Monro | Σγ^(t) = ∞, Σ(γ^(t))² < ∞ ⇒ SGD converges (e.g. γ^(t) = 1/t^α, α ∈ (0.5,1]). |
| Grid search | brute-force over a grid; 10^D evaluations for 10 values/dim ("curse of dimensionality"). |
| Ill-conditioning / pre-conditioning | very different curvature across directions; fix by feature normalization / rescaling. |
| Gram matrix | XᵀX ∈ ℝ^{D×D}; invertible ⇔ rank(X) = D (full column rank). |
| Normal equations | Xᵀ(y − Xw) = 0 ⇒ w★ = (XᵀX)⁻¹Xᵀy (least squares). |
| ϕ(x) | augmented feature vector, e.g. polynomial basis [1, x, …, x^M]; M = max degree. |
| λ, λ' | regularization strength; ridge closed form uses λ' = 2Nλ: w = (XᵀX + λ'I)⁻¹Xᵀy. |
| MLE / MAP | maximum likelihood (Gaussian noise ⇒ MSE, Laplace ⇒ MAE) / maximum a posteriori (Gaussian prior ⇒ ridge, Laplace prior ⇒ lasso). |
| F(w) | Fisher information −E[∂²L/∂w∂wᵀ]. |
| 𝒟, 𝒟_x, 𝒟_ε | data distribution on 𝒳 × 𝒴 (S ~ 𝒟 i.i.d.); input marginal; noise distribution (lecture 04). |
| 𝒜, f_S = 𝒜(S) | learning algorithm and the predictor it outputs on dataset S; f_{S,λ} shows the hyperparameter. |
| L_𝒟(f) | true / expected / generalization risk 𝔼_{(x,y)~𝒟}[ℓ(y, f(x))]. Not computable. |
| L_S(f) | empirical risk (1/\|S\|) Σ_{(x,y)∈S} ℓ(y, f(x)). L_S(f_S) = training error; L_{S_test}(f_{S_train}) = test error. |
| Generalization gap | \|L_𝒟(f) − L_S(f)\|. |
| Hoeffding | ℓ ∈ [a,b], f independent of S_test: \|L_𝒟 − L_{S_test}\| ≤ √((b−a)² ln(2/δ)/(2\|S_test\|)) w.p. ≥ 1−δ; K models: ln(2K/δ). |
| M-fold CV | = K-fold cross-validation (lecture 04 uses M because K = # hyperparameter values). |
| Bias² / variance / noise | (f(x₀) − 𝔼_S f_S(x₀))² / 𝔼_S(f_S(x₀) − 𝔼_S f_S(x₀))² / Var ε; sum = expected true error at x₀ (square loss, y = f(x) + ε). |
| Double descent | test risk decreases again past the interpolation threshold (over-parameterized regime). |
| 0-1 loss, Bayes classifier f* | 𝟙_{y≠y'}; f*(x) = argmax_y ℙ(Y = y \| X = x), minimizes the true 0-1 risk (lecture 05a). |
| Functional margin, surrogate ϕ | y·g(x) for a score g with prediction sign(g(x)); ϕ convex surrogate of 𝟙_{yg(x)≤0} (logistic, hinge, square). |
| Margin | distance from the separating hyperplane to the closest point; max-margin → SVM. |
| σ(η) | logistic/sigmoid 1/(1 + e^{−η}); 1 − σ(η) = σ(−η); σ' = σ(1 − σ). logit = σ⁻¹ = log(p/(1 − p)) (log-odds). |
| Logistic regression | p(1\|x) = σ(xᵀw); NLL L(w) = (1/N) Σ [−yₙxₙᵀw + log(1 + e^{xₙᵀw})] (y ∈ {0,1}); ∇L = (1/N)Xᵀ(σ(Xw) − y); ∇²L = (1/N)XᵀSX. |
| Newton's method | w_{t+1} = w_t − γ_t ∇²L(w_t)⁻¹∇L(w_t) (damped). |
| Hard / soft SVM | min ½‖w‖² s.t. yₙxₙᵀw ≥ 1 (separable) / min (λ/2)‖w‖² + (1/N)Σ[1 − yₙxₙᵀw]₊ (hinge + ridge); y ∈ {−1, 1}; margin 1/‖w‖ (lecture 06a). |
| Hinge loss, [z]₊ | [1 − η]₊ with η = yxᵀw; [z]₊ = max{0, z} = max_{α∈[0,1]} αz. |
| ξₙ (slack) | soft-SVM constraint relaxation yₙxₙᵀw ≥ 1 − ξₙ; optimal ξₙ = [1 − yₙxₙᵀw]₊. |
| SVM dual, α | max_{α∈[0,1]ᴺ} αᵀ1/N − αᵀYXXᵀYα/(2λN²), Y = diag(y); w(α) = XᵀYα/(λN). αₙ > 0 ⇔ **support vector**. |
| Weak / strong duality | max_α min_w G ≤ min_w max_α G always; equality if G convex–concave on convex compact domains. |
| Kernel (Gram) matrix K | XXᵀ ∈ ℝᴺˣᴺ (inner products of samples); ≠ XᵀX ∈ ℝᴰˣᴰ. |
| Push-through identity | (PQ + Iₘ)⁻¹P = P(QP + Iₙ)⁻¹; gives ridge w\* = (1/N)Xᵀ((1/N)XXᵀ + λI_N)⁻¹y = Xᵀα\* (lecture 07a). |
| Representer theorem | for any loss + (λ/2)‖w‖², every minimizer w\* = Xᵀα\* ∈ span{xₙ}. |
| Kernel κ(x, x′), feature map ϕ | κ = ϕ(x)ᵀϕ(x′); K = ΦΦᵀ; prediction Σₙ κ(x, xₙ)αₙ. Linear, polynomial (1 + xᵀx′)ᵈ, RBF exp(−‖x − x′‖²) (infinite-dim ϕ). |
| Mercer's condition | κ is a valid kernel ⇔ symmetric and every Gram matrix (κ(xᵢ, xⱼ))ᵢⱼ is PSD. Closed under α,β ≥ 0 sums and products (not differences). |
| MLP / fully connected NN | x⁽ˡ⁾ = ϕ((W⁽ˡ⁾)ᵀx⁽ˡ⁻¹⁾ + b⁽ˡ⁾), L hidden layers of K neurons, ϕ = activation (⚠ same letter as feature map); O(dK + K²L) parameters (lecture 07b). |
| Activations | sigmoid σ; ReLU (x)₊ = max{0, x}; GELU x·Φ(x) ≈ x·σ(1.702x). |
| Universal approximation (Barron) | one hidden layer, n neurons: ∫_{‖x‖≤r}(f − fₙ)² ≤ (2Cr)²/n if ∫\|ω\|\|f̂(ω)\|dω ≤ C. ReLU nets = exactly the continuous PWL functions in 1-D (weight = slope change, bias = kink). |
| Backpropagation, z⁽ˡ⁾, δ⁽ˡ⁾ | z⁽ˡ⁾ = (W⁽ˡ⁾)ᵀx⁽ˡ⁻¹⁾ + b⁽ˡ⁾ (pre-activation), δ⁽ˡ⁾ = ∂ℒₙ/∂z⁽ˡ⁾; δ⁽ᴸ⁺¹⁾ = z⁽ᴸ⁺¹⁾ − yₙ, δ⁽ˡ⁾ = (W⁽ˡ⁺¹⁾δ⁽ˡ⁺¹⁾) ⊙ ϕ′(z⁽ˡ⁾); ∂ℒₙ/∂wᵢⱼ⁽ˡ⁾ = δⱼ⁽ˡ⁾xᵢ⁽ˡ⁻¹⁾, ∂ℒₙ/∂bⱼ⁽ˡ⁾ = δⱼ⁽ˡ⁾; cost O(K²L) (lecture 08a). ⊙ = Hadamard (entrywise) product. |
| He initialization | wᵢ ∼ 𝒩(0, σ²I) with σ² = 2/K for ReLU (preserves the variance of pre-activations); Xavier = 1/K. |
| BatchNorm / LayerNorm | normalize each pre-activation over the mini-batch (BN; fixed EMA statistics at inference) / over the features of one sample (LN; same at train and test), then γ ⊙ z̄ + β. |
| Convolution (filter f, size K, stride S, padding P) | xₙ,ₘ⁽¹⁾ = Σ_{k,l} f_{k,l}x⁽⁰⁾_{nS+k,mS+l}; weight sharing + local connectivity; W_out = ⌊(W_in + 2P − K)/S⌋ + 1; receptive field 1 + Σⱼ(K⁽ʲ⁾ − 1)Πᵢ<ⱼS⁽ⁱ⁾ (lecture 08b). |
| Pooling | max / average over a window, downsampling, no parameters. |
| Residual / skip connection | Y = R(X) + X; makes very deep nets trainable. |
| Weight decay, dropout, data augmentation | ℓ₂ penalty (λ/2)Σ‖W⁽ˡ⁾‖²_F (biases excluded), step (1 − ηλ)w − η∇ℒ / keep each node with prob. p at training, scale by p at test (or 1/p at train) / label-preserving transforms τ added to the training set. |
| k-NN, nbh_{S,k}(x) | k nearest training points to x; predict majority vote (classif.) / average (regression). Non-parametric, no training. |
| Curse of dimensionality | in high d, neighbourhoods are not local (box capturing 1 % of U[0,1]¹⁰ has side 0.63); N must grow exponentially in d. |
| 1-NN bound | 𝔼[L(f_S)] ≤ 2L(f*) + 4c√d N^{−1/(d+1)} for c-Lipschitz η(x) = ℙ(Y = 1 \| x). |
| Transformer notation (lecture 09a) | T = sequence length (#tokens), D = token dimension, X ∈ ℝᵀˣᴰ (**rows = tokens, row vectors**); Q = XW_Q, K = XW_K ∈ ℝ^{T×D_K}, V = XW_V ∈ ℝ^{T×D_V}; P = softmax(QKᵀ/√D_K) ∈ [0,1]^{T×T} (row-wise, rows sum to 1); Z = PV. H heads, Z = [Z₁…Z_H]W_O, W_O ∈ ℝ^{HD_V×D}. W_emb (token/patch embedding), W_pos ∈ ℝ^{T×D} (positional embedding). Causal mask M: Mᵢⱼ = −∞ for j > i. Cost O(T²). |
| SA / MLP / LN (transformer block) | self-attention mixes between tokens; MLP(X) = φ(XW₁)W₂ per token; pre-LayerNorm + skip connections around both. |
| Encoder / decoder | encoder: whole sequence at once, fixed-size output (tagging, classification); decoder: autoregressive xₜ₊₁ ∼ softmax(f(x₁…xₜ)) (GPT); encoder–decoder: translation. ViT = Vision Transformer (16×16 patches). |
| Adversarial risk R_ε(f) (lecture 09b) | 𝔼_𝒟[max_{‖x̂−X‖≤ε} 1_{f(x̂)≠Y}] ≥ R(f) = ℙ[f(X) ≠ Y]. g = pre-sign score (f = sign g), ℓ̃(x) = ℓ(y g(x)), δ = x̂ − x, B_p(ε) = ℓp ball. |
| FGSM / PGD | one-step ℓ∞ attack x̂ = x + ε sign(∇ₓℓ̃(x)) / iterated steps + projection Π onto the ε-ball (ℓ∞: clip each coordinate; ℓ₂: rescale). |
| Adversarial training | min_θ (1/N) Σₙ max_{‖x̂ₙ−xₙ‖≤ε} ℓ(yₙg_θ(x̂ₙ)); inner max by PGD, gradient step on θ at x̂ₙ⋆. White-box (gradients known) vs black-box (score-/decision-based queries, transfer attacks, model stealing). |
| Fairness notation (lecture 10a) | A = sensitive attribute, R = r(X) score, D = 1{R > t} decision (⚠ D also = input dimension elsewhere). **Independence** D ⊥ A (equal acceptance rates); **separation** D ⊥ A \| Y (equal TPR/FPR); **sufficiency** Y ⊥ A \| R (calibration by group, ℙ(Y = 1 \| R = r) = r). Mutually exclusive except degenerate cases; no fairness through unawareness. |
| K-means (lecture 10b) | zₙₖ ∈ {0,1}, Σₖ zₙₖ = 1 (one-hot assignment), centroids μₖ, K clusters (⚠ K = width in 08a); ℒ(z, μ) = Σₙ Σₖ zₙₖ‖xₙ − μₖ‖² (WCSS); alternate assignment / mean update; monotone, finite, local optimum only. Matrix form ‖Xᵀ − MZᵀ‖²_F. K-means++: next centre sampled ∝ D(xₙ)². |
| GMM | latent Z, ℙ(Z = k) = πₖ (mixing weights), p(x) = Σₖ πₖ 𝒩(x \| μₖ, Σₖ) (⚠ Σₖ = covariance). K-means = hard-assignment, identity-covariance limit. EM in 11a. |
| EM (lecture 11a) | latent Z, responsibilities qₖ(xₙ) = p(zₙ = k \| xₙ, θ) = πₖ𝒩(xₙ\|μₖ,Σₖ)/Σⱼπⱼ𝒩(xₙ\|μⱼ,Σⱼ); ℒ(θ) = log p(X \| θ) (incomplete) = ℒ(q, θ) + KL(q ‖ p(Z \| X, θ)), ℒ(q, θ) = 𝔼_q[log p(X, Z \| θ)] + H(q) (lower bound / ELBO); E-step q = posterior, M-step max expected complete log-likelihood Q(θ; θ⁽ᵗ⁾); hard EM = argmax assignment (K-means = hard EM, πₖ = 1/K, Σₖ = σ²I). Soft EM iteration O(NKD³). |
| Matrix factorization (lecture 11b) | X ∈ ℝ^{D×N} ratings (rows = items d, columns = users n), Ω = observed entries, X ≈ WZᵀ, W ∈ ℝ^{D×K}, Z ∈ ℝ^{N×K}; ℒ = ½Σ_Ω[x_dn − w_dᵀz_n]² + (λ_w/2)‖W‖²_F + (λ_z/2)‖Z‖²_F; not jointly convex, not identifiable. **SGD**: e = x_dn − w_dᵀz_n, w_d += γe z_n, z_n += γe w_d (O(K)). **ALS**: Zᵀ = (WᵀW + λ_zI_K)⁻¹WᵀX, Wᵀ = (ZᵀZ + λ_wI_K)⁻¹ZᵀXᵀ. |
| Word embeddings (lecture 12a) | 𝒱 = vocabulary (D words), n_dn = co-occurrence count of word d with context word n, x_dn = log n_dn, Ω = non-zero entries; X ≈ WZᵀ, W ∈ ℝ^{D×K} (word vectors), Z ∈ ℝ^{N×K} (context vectors), same notation as recommender MF (11b). **GloVe**: min ½Σ_Ω f_dn[x_dn − (WZᵀ)_dn]², f_dn = min{1, (n_dn/n_max)^α}, α = ¾. **Skip-gram** (word2vec): logistic regression real vs fake (negative-sampled) pairs, predicts context from center word. **FastText**: supervised, min Σₙ f(yₙWZᵀxₙ), xₙ = bag-of-words, W ∈ ℝ^{1×K}. |
| LLM notation (lecture 12b) | autoregressive p(x₁:t) = Πₜ p(xₜ \| x₁:t−1), loss = −Σₜ log p(xₜ \| x₁:t−1) (cross-entropy); **BPE** = byte pair encoding (tokenizer, merges frequent pairs); **ICL** = in-context learning (no weight update), **CoT** = chain-of-thought; **SFT** = supervised fine-tuning; **RLHF** = RL from human feedback, reward model R_φ trained with −log σ(R_φ(x, xₐ) − R_φ(x, x_b)); **RLVR** = RL from verifiable reward; π_θ = LLM as policy, π̂_θ = old/reference policy; **PPO** objective 𝔼_{π̂}[(π_θ/π̂_θ)R_φ] − β D_KL(π̂_θ ‖ π_θ); TRPO = KL constraint ≤ δ. |
| Self-supervised (lecture 13a) | **pretext task** g(x) = (x_in, x_out), f : x_in ↦ x̂_out, then transfer to a **downstream task**. **MLM** (BERT: 15 % selected, 80 % [MASK] / 10 % random / 10 % kept) + **NSP** on [CLS]; [SEP] separates sentences; token + segment + position embeddings. **Joint embedding** f(x₁) ≈ f(x₂) (two views); **collapse** = constant f; **BYOL** target = EMA of online net. **SimCLR**: h = f₁(x) encoder, z = f₂(h) projector, s_ik = cosine, ℓ_{i,j} = −log[exp(s_ij/τ)/Σ_{k≠i}exp(s_ik/τ)], τ = temperature, 2B − 2 negatives. **CLIP**: image + text encoders, shared space, zero-shot via class prompts. |
| Generative models (lecture 13b) | p_d data, p_z noise, p_g = law of G(z); G_θ generator, D_φ discriminator; V(G, D) = 𝔼_{p_d}[log D(x)] + 𝔼_{p_z}[log(1 − D(G(z)))]; D*(x) = p_d/(p_d + p_g); V(G, D*) = −log 4 + 2D_JS(p_d ‖ p_g). Diffusion: X₀ … X_T, X_{t+1} \| X_t ∼ 𝒩(αX_t, (1 − α²)I), X_t = αᵗX₀ + √(1 − α²ᵗ)ξ_t, score ∇log p_t, s_θ(t, x) = −ξ̂_θ(t, x)/√(1 − α²ᵗ), loss ½Σ_t 𝔼‖ξ̂_θ − ξ_t‖² (⚠ exams use DDPM symbols √ᾱₜ, 1 − ᾱₜ). W₁ = Wasserstein-1 (WGAN critic 1-Lipschitz). |
| O(·) | big-O complexity. Matrix–vector O(ND); matrix–matrix (N×D)(D×K) O(NDK). |

## General ML terms (from the syllabus; details added as lectures happen)
| Term | One-liner |
|---|---|
| Regression / classification / clustering / dimensionality reduction | predict real output / predict discrete label / group unlabeled data / compress features. |
| Overfitting | fitting noise; low train loss, high test loss. |
| Regularization | penalty on w (ridge = λ‖w‖₂², lasso = λ‖w‖₁) to fix identifiability/overfitting. |
| Cross-validation | estimating generalization by held-out folds; used for model/hyperparameter selection. |
| Bias–variance trade-off | decomposition of expected test error. |
| Standardization | (x − mean)/std per feature; ≠ whitening (which also decorrelates). |
| Vectorization | replacing Python loops by NumPy array ops (10–100× faster). |
| ML4Science | Project 2 format: ML applied to a research lab's problem. |
| AICrowd | competition platform for Project 1. |
| Noto | EPFL's hosted JupyterLab. |

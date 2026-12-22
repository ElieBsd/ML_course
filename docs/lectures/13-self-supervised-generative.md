# Lecture 13 — Self-supervised Learning; Generative Models (GANs, Diffusion)

> ⚠ **Mock-exam guard:** some lines below cite finals **2024** (closed until 2027-01-05) and **2025** (closed until 2027-01-08). Skip them until the mock is sat (`docs/revision-plan.md`).

Sources (lecturer **Martin Jaggi**; pulled 2026-12-10):
- §A `lectures/13/lecture13a_self_supervised.pdf` (19 p., Tue 2026-12-08, credits R. West, A. Kosson, O. K. Yüksel) — pretext tasks, masked language modelling / BERT, joint-embedding methods (collapse, BYOL), contrastive learning (SimCLR loss, temperature, augmentations), CLIP
- §B `lectures/13/lecture13b_generative.pdf` (41 p., Wed 2026-12-09, credits T. Chavdarova, F. D'Angelo, L. Orlandic) — generative-model trade-offs, GANs (minimax game, alternating training, conditional GANs, DCGAN), diffusion models (forward/backward Markov chains, score, denoising score matching, noise prediction, training/sampling), optional: KL/JS, optimal discriminator, Wasserstein GAN, optimal transport

Semester **week 13** (12-08/09). Lab 13 (Thu 2026-12-10) = **GANs** (`labs/ex13/template/ex13.ipynb`, Swiss-roll toy GAN + optional DCGAN on MNIST) + P2 Q&A → matches §B.

**Slide numbering (Jaggi rule): printed "slide N" = PDF page N+1** for both decks (title page unnumbered). This sheet cites the **printed slide number** ("sl. N"); render with `pdftoppm -f N+1 -l N+1`.
**Annotated version:** Jaggi → `*_annotated.pdf` may arrive upstream (TODO — not yet published as of 2026-12-10). **Proxy:** 2025 decks (R. West, same content in a dense 2-column layout): `git show '48f3822^:lectures/13/lecture13a_annotated.pdf'` (13 p., handwriting integrated below as *(2025 ann.)*); no 2025 annotated 13b. 2024 decks (same as 2025): `lectures/2024/13/`.
- 13a: same content as 2025 (13 → 19 p.), rewritten as one idea per slide; **new or more explicit in 2026**: the 80/10/10 BERT masking table (sl. 6), the 2B − 2 negatives count (sl. 12), a **numeric temperature example** (sl. 13), the summary table (sl. 18).
- 13b: same content as 2025 (33 → 41 p.), re-laid out; sl. 27–37 marked **"Optional material"** (in 2025 these were appendix pages).

Formulas: 13a mostly text; 13b formulas extracted with broken glyphs (𝔼, 𝒩 detached) and reconstructed from the layout + 2023/2025 exam solutions, which use the same notation.

## §A Self-supervised learning (13a)
- **Where the signal comes from (sl. 1):** labels are expensive. A transformation of an **unlabelled** example supplies both input and target: **g(x) = (x_in, x_out)**, learn **f : x_in ↦ x̂_out**. This is the **pretext task**; **transfer learning** then reuses the learned representation on a **downstream task** with fewer labels. *(2025 ann.:* pretext task = "fake task"; g often random.)
- **Image pretext tasks (sl. 2):** rotation prediction (target ∈ {0°, 90°, 180°, 270°}), colorization (predict colour channels from grayscale), relative patch placement.
- **Two text tasks (sl. 3):** **masked language modelling** (She [MASK] her coffee → drank; uses context on **both sides**) vs **next-token prediction** (sees only the prefix; can continue a prompt → generation; see 12b).
- **BERT (sl. 4–7):** Bidirectional Encoder Representations from Transformers = **encoder-only** transformer, every token attends to every other (both sides); one contextual vector per input token. Input = **[CLS] sentence A [SEP] sentence B [SEP]**; embedding = **token + segment (A/B) + position** embeddings (summed). Pretraining has **two targets**:
  1. **MLM:** select **15 %** of tokens; of these **80 % → [MASK], 10 % → random token, 10 % → unchanged** (reduces the train/fine-tune mismatch, since [MASK] never appears downstream); vocabulary **cross-entropy at the selected positions only**.
  2. **Next Sentence Prediction (NSP):** binary classifier on the final **[CLS]** vector: does sentence B follow A in the text? *(2025 ann.:* order matters, (A, B) ≠ (B, A).)
  Fine-tuning heads (sl. 7): [CLS] → sentence-pair or single-sentence classification (entailment, sentiment); start/end scores → **answer span** (QA); per-token labels → NER.
- **Joint-embedding methods (sl. 8):** a random transformation makes **two views** x₁, x₂ of the same observation; train the encoder so that **f(x₁) ≈ f(x₂)** (invariance to the augmentation).
- **Collapse (sl. 9):** a **constant encoder f(x) = c** satisfies f(x₁) = f(x₂) trivially but distinguishes nothing. Fixes: **contrastive** learning (negatives) or **non-contrastive** methods, e.g. **BYOL** (Bootstrap Your Own Latent): an **online** network predicts the other view's **target** embedding; target weights = **exponential moving average** of the online weights.
- **Contrastive learning (sl. 10):** anchor x, **positive** x⁺ (another view of the same image), **negative** x⁻ (view of a different image): want **s(f(x), f(x⁺)) > s(f(x), f(x⁻))**.
- **SimCLR architecture (sl. 11):** view → **encoder h = f₁(x)** → **projector z = f₂(h)**; loss computed on z; train both jointly; **downstream uses h** (the encoder output), not z.
- **SimCLR loss, NT-Xent (sl. 12):** cosine similarity **s_ik = z_iᵀz_k / (‖z_i‖₂‖z_k‖₂)**, temperature τ > 0:
  **ℓ_{i,j} = −log [ exp(s_ij/τ) / Σ_{k≠i} exp(s_ik/τ) ]** (softmax cross-entropy where the "class" is the positive partner j). With **B images × 2 views**, each anchor has **1 positive and 2B − 2 negatives**; average over all anchors. *(2025 ann.:* the fraction = probability of the correct prediction; it is a softmax.)
- **Temperature (sl. 13):** fixed cosines 0.8 (positive), 0.6, 0.2 → probabilities 50.7 / 34.0 / 15.3 % at τ = 0.5 and 87.9 / 11.9 / 0.2 % at τ = 0.1. **Lower τ sharpens the softmax and amplifies the existing ranking** (more weight on hard negatives); if a negative were the closest match, lowering τ would give the wrong match more probability.
- **Augmentations (sl. 14–15):** two augmentations drawn **independently** per image; SimCLR's key combination = **strong random crop (+ resize) + colour distortion**; also tested: flip, grayscale, rotation, cutout, Gaussian noise/blur, Sobel. Random crops create **global ↔ local** views (crop A inside crop B: link detail to scene) and **adjacent** views (C, D: predict shared source from context).
- **CLIP (sl. 16–17):** image encoder + text encoder map pictures and captions into a **shared embedding space**; in a batch compare every image with every caption; the **matching (diagonal) pairs must score higher** than mismatched ones (contrastive across modalities). *(2025 ann.:* text encoder = transformer, image encoder = CNN/ViT; OpenAI.) **Zero-shot classification:** encode a prompt per class ("A photo of a bird.") and pick the class with the highest cosine similarity to the image embedding: **no labelled examples** of the target classes (few-shot = a few).
- **Summary table (sl. 18):** MLM (target = original token at masked positions) · next-token (next token) · BYOL (other view's target-network embedding) · SimCLR (matching view of the same image) · CLIP (matching image or caption). **The pretext task decides which information the representation is incentivised to keep.**

## §B Generative models (13b)
- **Discriminative vs generative (sl. 1):** discriminative models p(y | x); generative models learn **p(x)**. **Explicit** model = specifies a density; **implicit** model = only a way to **draw samples** (GAN).
- **Trilemma: quality / speed / diversity (sl. 2):** GANs = fast sampling, sharp images, **mode collapse** (parts of the distribution missing). Autoregressive models and normalizing flows = **exact likelihood**; autoregressive sampling slow (sequential); flows sample fast but expensive to train. VAEs = optimize a **lower bound** on the log-likelihood, stable, less sharp. Diffusion = diverse, high quality, **slow** (many denoising steps).

**GANs**
- **Game (sl. 3):** generator **G_θ** turns noise into samples (implicit model); discriminator **D_φ** distinguishes generated from real. Each player minimizes its own loss with the other fixed; equilibrium = mutual best responses **θ* ∈ argmin_θ ℒ_θ(θ, φ*)**, **φ* ∈ argmin_φ ℒ_φ(θ*, φ)**. If ℒ_θ = −ℒ_φ: **zero-sum minimax game**.
- **Roles (sl. 4):** D(x) = estimated probability that x is real; trained on real data (label 1) and generated data (label 0). z ∼ p_z (e.g. standard Gaussian), G(z) ∼ p_g; G is trained so that D calls its samples real.
- **Objective (sl. 5):** **min_G max_D V(G, D) = 𝔼_{x∼p_d}[log D(x)] + 𝔼_{z∼p_z}[log(1 − D(G(z)))]**. D minimizes −V (= binary cross-entropy); G minimizes the **second term only** (first does not depend on G). With unlimited capacity the optimum is **p_g = p_d**, then **D(x) = ½** on the support and **V = −log 4**.
- **Alternating training (sl. 6):** repeat T times: (1) minibatch of real x and noise z, G fixed: **φ ← φ − η∇_φℒ_φ**; (2) **fresh noise**, updated D fixed, **backpropagate through D** into G: **θ ← θ − η∇_θℒ_θ**. In practice Adam.
- **Conditional GANs (sl. 7):** learn p(x | c); **both** G and D receive the condition c (class label as one-hot, edge map, visible part of an image, previous video frames).
- **DCGAN (sl. 8):** generator expands a latent vector into an image with **transposed convolutions**; discriminator = CNN → real/fake. Examples (sl. 9–11): pix2pix edges/sketches → photos, GauGAN (semantic map → landscape), StyleGAN faces, BigGAN class-conditional 512×512.

**Diffusion models**
- **Idea (sl. 12):** forward: add a little Gaussian noise at each step until pure noise; generate by running a **learned denoising process in reverse**; **one network for all time steps**.
- **Markov chains (sl. 13):** X₀ ∼ p₀ (data); **p(x_{0:T}) = p₀(x₀) Π_{t=0}^{T−1} p(x_{t+1} | x_t)**, marginals p_t(x_t) = ∫ p(x_t | x_{t−1}) p_{t−1}(x_{t−1}) dx_{t−1}. Bayes: **p(x_t | x_{t+1}) = p(x_{t+1} | x_t) p_t(x_t) / p_{t+1}(x_{t+1})**, so also p(x_{0:T}) = p_T(x_T) Π p(x_t | x_{t+1}).
- **Gaussian noising (sl. 14):** 0 < α < 1, **X_{t+1} | X_t ∼ 𝒩(αX_t, (1 − α²)I_d)** ⇒ **X_t | X₀ ∼ 𝒩(αᵗX₀, (1 − α²ᵗ)I_d)**. For large T, p_T ≈ 𝒩(0, I_d) (data contribution fades). **Ancestral sampling:** X_T from the reference, then X_t | X_{t+1} for t = T−1 … 0; the hard part = the reverse transition.
- **Score (sl. 15):** p(x_t | x_{t+1}) = p(x_{t+1} | x_t) exp[log p_t(x_t) − log p_{t+1}(x_{t+1})]; for small steps a Taylor expansion gives an approximately Gaussian reverse transition with **mean μ_rev ≈ (2 − α)x_{t+1} + (1 − α²)∇log p_{t+1}(x_{t+1})** and covariance (1 − α²)I_d. **Score = ∇ₓ log p_t(x)** (gradient of the log density w.r.t. the sample), **intractable** because p_t is unknown.
- **Denoising score matching (sl. 16–17):** network s_θ(t, x) ≈ score; ideal loss **ℒ(θ) = ½𝔼_{X_t}‖s_θ(t, X_t) − ∇log p_t(X_t)‖²** (intractable). Identity **∇log p_t(x_t) = 𝔼_{X₀|X_t=x_t}[∇_{x_t} log p(x_t | X₀)]** ⇒ expand the square, replace the cross term, complete the square: **ℒ(θ) = C₂ + ½𝔼_{X₀,X_t}‖s_θ(t, X_t) − ∇log p(X_t | X₀)‖²**, constants independent of θ ⇒ **same minimizer**, and the conditional score is known from the forward process (2023 Q41 = this derivation, 3 pts).
- **Noise prediction (sl. 18):** **X_t = αᵗX₀ + √(1 − α²ᵗ) ξ_t**, ξ_t ∼ 𝒩(0, I_d) ⇒ **∇log p(X_t | X₀) = −(X_t − αᵗX₀)/(1 − α²ᵗ) = −ξ_t/√(1 − α²ᵗ)**. Parameterize **s_θ(t, X_t) = −ξ̂_θ(t, X_t)/√(1 − α²ᵗ)** → the network **predicts the added noise**.
- **All noise levels (sl. 19):** t is an input; joint loss ½Σ_{t=1}^T 𝔼‖s_θ(t, X_t) − ∇log p(X_t | X₀)‖²; common equal-weight version **min_θ ½Σ_t 𝔼‖ξ̂_θ(t, X_t) − ξ_t‖²** (simple L2 loss).
- **U-Net denoiser (sl. 20):** input = noisy image + **time embedding** (sinusoidal / random Fourier features, injected by addition or adaptive group norm); residual blocks + self-attention; output at image resolution.
- **Training (sl. 21):** draw X₀, **t ∼ Uniform{1..T}**, ξ ∼ 𝒩(0, I); build X_t = αᵗX₀ + √(1 − α²ᵗ)ξ **in one step** (no need to simulate the chain); step θ ← θ − η∇_θ ½‖ξ̂_θ(t, X_t) − ξ‖².
- **Sampling (sl. 22):** X_T ∼ 𝒩(0, I); for t = T−1 … 0: **X_t = (2 − α)X_{t+1} + (1 − α²)s_θ*(t+1, X_{t+1}) + √(1 − α²) ξ_{t+1}** (fresh noise each step); return X₀.
- **EMA + conditioning (sl. 23):** weight average **θ̄_{n+1} = (1 − β)θ̄_n + βθ_n** to smooth training; conditional generation: feed label/text y with the time embedding, learn s_θ(t, x, y) with the same loss → **text-to-image** (sl. 24). Applications (sl. 25): images/video, audio (WaveGAN, MelGAN), synthetic tabular data (TabDDPM), science. Summary sl. 26.

**Optional material (sl. 27–37)**
- **KL / JS (sl. 27):** D_KL(p ‖ q) = ∫ p log(p/q) (asymmetric); **D_JS(p ‖ q) = ½D_KL(p ‖ m) + ½D_KL(q ‖ m)**, m = (p + q)/2 (symmetric).
- **Optimal discriminator (sl. 28):** for fixed G, maximize a log y + b log(1 − y) pointwise (a = p_d(x), b = p_g(x)): **D*(x) = p_d(x) / (p_d(x) + p_g(x))** (concave ⇒ max).
- **Equilibrium (sl. 29):** **V(G, D*) = −log 4 + 2 D_JS(p_d ‖ p_g)** ⇒ minimized iff p_g = p_d, then D* = ½, V = −log 4.
- **Disjoint supports (sl. 30):** P = δ₀, Q = δ_θ: KL = ∞ and **JS = log 2 for every θ ≠ 0** ⇒ no gradient toward the target (vanishing-gradient motivation for WGAN).
- **Wasserstein-1 (sl. 31):** W₁(p_d, p_g) = inf_{γ∈Π(p_d,p_g)} 𝔼_{(X,Y)∼γ}‖X − Y‖ (earth mover's: mass × distance); **W₁(δ₀, δ_θ) = |θ|**, continuous in θ.
- **WGAN (sl. 32):** Kantorovich–Rubinstein: **W₁ = sup_{‖f‖_Lip≤1} 𝔼_{p_d}[f(X)] − 𝔼_{p_g}[f(X)]**; real-valued **critic** D (1-Lipschitz): min_G max_D 𝔼_{p_d}[D(x)] − 𝔼_{p_z}[D(G(z))].
- **Lipschitz constraints (sl. 33):** WGAN = weight clipping; WGAN-GP = gradient penalty on real–fake interpolations; DRAGAN = gradient penalty near real data; SNGAN = **spectral normalization** (largest singular value by power iteration); BigGAN = spectral norm on both nets.
- **OT (sl. 34–37):** continuous W_c(μ, ν) = inf_γ ∫c dγ; discrete W₁(P, Q) = min_{Π∈Π(P,Q)} ⟨Π, D⟩ (rows/cols sum to P, Q); duality proof sketch via potentials φ, ψ with φ(y) − ψ(x) ≤ c(x, y) → 1-Lipschitz critic.

## Notation
- 13a: g(x) = (x_in, x_out) pretext transformation, f encoder; [CLS], [SEP], [MASK]; SimCLR h = f₁(x) representation, z = f₂(h) projection, s_ik cosine similarity, τ temperature, B images per batch (2B views); BYOL online/target networks (target = EMA).
- 13b: p_d (= p_data) data distribution, p_z noise, p_g distribution of G(z); G_θ generator, D_φ discriminator/critic; V(G, D) GAN value; diffusion: X₀ … X_T chain, α noise constant, ξ_t ∼ 𝒩(0, I_d) noise, p_t marginal, ∇log p_t score, s_θ(t, x) score network, ξ̂_θ(t, x) noise predictor, θ̄ EMA weights (β rate); W₁ Wasserstein-1, D_JS Jensen–Shannon, Π(μ, ν) couplings. ⚠ 2024/2025 exams use the **DDPM parameterization** 𝒩(√αₜ x_{t−1}, (1 − αₜ)I), ᾱₜ = Πₛ αₛ ⇒ X_t | X₀ ∼ 𝒩(√ᾱₜ X₀, (1 − ᾱₜ)I): same idea, different symbols (here αᵗ and 1 − α²ᵗ).

## Exam-relevant points / pitfalls
- **GAN deployment:** only the **generator** is needed to synthesize data; the discriminator is used for training only (2020 Q20; 2022 Q29 "only the discriminator for data synthesis" → **False**).
- The discriminator classifies **real vs fake**, not semantic classes (2021 Q20: "D can classify goat vs non-goat" is the **false** statement). A GAN generator can produce **unseen** samples of the learned distribution.
- **Perfect discriminator accuracy = failure, not optimum** (2024 Q33 **False**): at equilibrium D = ½ everywhere (50 % accuracy), V = −log 4.
- **Optimal D for fixed G = p_d / (p_d + p_g)** (2025 Q28, MCQ — derived on an "optional" slide, sl. 28: learn it).
- **GANs vs diffusion:** GANs train **two networks** (G, D), diffusion **one** denoiser shared across all t with a **simple L2 loss** (2022 Q10); "diffusion models train two models, one for the forward and one for the backward process" → **False** (2024 Q22, ticked box: the forward process is **fixed**, not learned; ⚠ the official solution *text* of Q22 is a slip, it talks about "predicting the exact noise").
- **Diffusion forward process:** X_T → 𝒩(0, I) as T → ∞ (2023 Q39); closed-form marginal by reparameterization + merging independent Gaussians (2025 Q51, 4 pts open: X_t = √ᾱₜX₀ + √(1 − ᾱₜ)ξ, by induction).
- **Why the reverse step is not computable directly:** the marginal p_t (hence the score) is intractable (2023 Q40).
- **Denoising score matching = noise prediction** (2025 Q36 **True**; 2023 Q41 derivation, Q42 interpretation: ∇log p(x_t | x₀) = −ξ/√(1 − α²ᵗ), so regressing the score = predicting the noise; 2024 Q22 noise-prediction ↔ DSM equivalence is a true statement).
- **BERT** = encoder-only, **bidirectional**, MLM + NSP; **not** causal next-token prediction (2025 Q30 **False**). Masked tokens are predicted **in parallel and independently** given the visible context (2024 Q35 **True**). BERT can still be **adapted** to autoregressive generation by repeatedly predicting a trailing [MASK] (2024 Q28 "cannot be used" → **False**).
- **Contrastive learning (2024 Q21):** augmentations must be **chosen** to keep semantics and vary nuisances (not "all augmentations with equal probability" → the **false** statement); crops of the same image → similar embeddings, of different images → dissimilar; **τ controls the sensitivity to hard vs easy negatives** (lower τ = sharper, focus on hard negatives; sl. 13).
- Collapse: invariance alone admits the constant encoder → need negatives (contrastive) or an asymmetric trick (BYOL EMA target).
- SimCLR: downstream uses the **encoder output h**, not the projection z; 2B − 2 negatives per anchor.
- CLIP zero-shot: classify with **text prompts** of class names, **no labelled training examples** of those classes.
- GPT training uses **teacher forcing**, autoregressive feeding only at inference (2023 Q32, filed under "self-supervised learning"; see 12b).

## Not exam material
- 13b sl. 27–37 are marked **"Optional material"** (KL/JS, optimal discriminator, equilibrium, Wasserstein, WGAN, Lipschitz variants, OT duality) — but **2025 Q28 asked the optimal discriminator** (MCQ), so know sl. 28–29 at least. 2025 was set by R. West; the 2026 exam is by Flammarion & Jaggi.
- Specific models/papers on example slides (GauGAN, StyleGAN, BigGAN sizes, U-Net details, TabDDPM, MelGAN) are illustrative.

## Exercises mentioned
- Lab 13 (2026-12-10): GANs in PyTorch, `labs/ex13/template/ex13.ipynb` (Colab GPU): Swiss-roll toy GAN (MLP G/D, alternating BCE updates), optional DCGAN on MNIST (spectral-norm option). = 2025 `gans.ipynb` with minor edits (12/15 cells identical).
- Lab 12 (2026-12-03): GPT trained on multiplication (next-token prediction = self-supervised pretext task, §A sl. 3).

# Lecture 08 — NN Training, SGD & Backpropagation; CNNs, Regularization, Data Augmentation, Dropout

> ⚠ **Mock-exam guard:** some lines below cite finals **2024** (closed until 2027-01-05) and **2025** (closed until 2027-01-08). Skip them until the mock is sat (`docs/revision-plan.md`).

Sources (lecturer **Nicolas Flammarion**; pulled 2026-11-04):
- §A `lectures/08/lecture08a.pdf` (31 p., Tue 2026-11-03) — Neural networks: training, SGD and backpropagation (+ initialization, BatchNorm/LayerNorm)
- §B `lectures/08/lecture08b.pdf` (40 p., Wed 2026-11-04) — Convolutional nets, residual nets, data augmentation, weight decay, dropout

Semester **week 8** (11-03/04). Lab 8 (Thu 2026-11-05) = this week's lab.

**Slide numbering:** no printed numbers → **"slide N" = PDF page N** (title = p. 1). Render with `pdftoppm -f N -l N`.
**Annotated version:** Flammarion → **none expected**. **Proxy:** 2025 decks (taught by R. West, slide credits Flammarion), same slides with extra build-up pages: `git show '48f3822^:lectures/08/lecture08a_annotated.pdf'` (34 p., annotated mostly p. 7–24) and `…/lecture08b_annotated.pdf` (47 p., almost no handwriting). Notes from them are marked *(2025 ann.)*.
- Page map 08a: 2026 p. 1–8 = 2025 p. 1–8; 2025 p. 9 (build-up) and **p. 10 "Description of NN parameters" were dropped** (shapes: W⁽¹⁾ ∈ ℝᵈˣᴷ, W⁽ˡ⁾ ∈ ℝᴷˣᴷ for 2 ≤ l ≤ L, W⁽ᴸ⁺¹⁾ ∈ ℝᴷ, b⁽ˡ⁾ ∈ ℝᴷ, b⁽ᴸ⁺¹⁾ ∈ ℝ — now drawn on p. 4); **2026 p. N = 2025 p. N+2 for 9 ≤ N ≤ 23**; p. 24–27 = 2025 p. 26–30 (one BN build-up merged); **p. N = 2025 p. N+3 for N ≥ 28**.
- Page map 08b: p. 1–4 = 1–4; p. 5 = 5–6; p. 6 = 7–8; p. 7 = 9–11; **p. N = 2025 p. N+4 for 8 ≤ N ≤ 12**; p. 13 = 17–19; **p. N = N+6 for 14 ≤ N ≤ 32**; p. 33 = 39–40; **p. N = N+7 for N ≥ 34**.
- Content identical to 2025 apart from the merged build-ups (text diff 2026-11-04).

Formulas below come from the PDF text layer, checked against the 2025 annotated renders where symbols were lost (e.g. √ in σ = √(2/K)).

## §A Training, SGD and backpropagation (08a)
- **Recap (p. 3–5):** NN = learned feature extractor f(x) + linear last layer, y = f(x)ᵀw. Layer map **x⁽ˡ⁾ = f⁽ˡ⁾(x⁽ˡ⁻¹⁾) := ϕ((W⁽ˡ⁾)ᵀx⁽ˡ⁻¹⁾ + b⁽ˡ⁾)**, W⁽¹⁾ ∈ ℝᵈˣᴷ, W⁽ˡ⁾ ∈ ℝᴷˣᴷ, W⁽ᴸ⁺¹⁾ ∈ ℝᴷ. ϕ non-linear. Output h(x) = f(x)ᵀw⁽ᴸ⁺¹⁾ + b⁽ᴸ⁺¹⁾; losses: square (regression), logistic log(1 + exp(−y h(x))) (y ∈ {−1, 1}), cross-entropy (multiclass) — same as 07b p. 16–17.
- **Training problem (p. 7):** ℒ(f) = 1/(2N) Σₙ (yₙ − f(xₙ))², minimize over all wᵢⱼ⁽ˡ⁾, bᵢ⁽ˡ⁾. Regularization easy to add (*2025 ann.:* + λ Σ (wᵢⱼ⁽ˡ⁾)², ℓ₂). **Non-convex** ⇒ no guarantee of reaching a global minimum.
- **SGD (p. 8):** sample n uniformly, ℒₙ = ½(yₙ − f(xₙ))², update (wᵢⱼ⁽ˡ⁾)ₜ₊₁ = (wᵢⱼ⁽ˡ⁾)ₜ − γ ∂ℒₙ/∂wᵢⱼ⁽ˡ⁾, same for bᵢ⁽ˡ⁾. In practice: step-size schedule, mini-batch, momentum, Adam. **Problem:** O(K²L) parameters; applying the chain rule independently for each is wasteful because of the compositional structure → **backpropagation reuses intermediate computations**.
- **Composition (p. 9–10):** f = f⁽ᴸ⁺¹⁾ ∘ f⁽ᴸ⁾ ∘ ⋯ ∘ f⁽²⁾ ∘ f⁽¹⁾, last layer linear y = (W⁽ᴸ⁺¹⁾)ᵀx⁽ᴸ⁾ + b⁽ᴸ⁺¹⁾. Goal: ∂ℒₙ/∂wᵢⱼ⁽ˡ⁾ and ∂ℒₙ/∂bᵢ⁽ˡ⁾ for all (i, j, l). "The specific form of the loss is not crucial."
- **Chain rule (p. 11–12):** pre-activation **z⁽ˡ⁾ = (W⁽ˡ⁾)ᵀx⁽ˡ⁻¹⁾ + b⁽ˡ⁾**, zⱼ⁽ˡ⁾ = Σₖ wₖⱼ⁽ˡ⁾xₖ⁽ˡ⁻¹⁾ + bⱼ⁽ˡ⁾. ∂ℒₙ/∂wᵢⱼ⁽ˡ⁾ = Σₖ (∂ℒₙ/∂zₖ⁽ˡ⁾)(∂zₖ⁽ˡ⁾/∂wᵢⱼ⁽ˡ⁾) = (∂ℒₙ/∂zⱼ⁽ˡ⁾)·xᵢ⁽ˡ⁻¹⁾ (only zⱼ depends on wᵢⱼ). So we need ∂ℒₙ/∂zⱼ⁽ˡ⁾, z⁽ˡ⁾, x⁽ˡ⁻¹⁾.
- **Forward pass (p. 13):** x⁽⁰⁾ = xₙ, z⁽ˡ⁾ = (W⁽ˡ⁾)ᵀx⁽ˡ⁻¹⁾ + b⁽ˡ⁾, x⁽ˡ⁾ = ϕ(z⁽ˡ⁾), output y = z⁽ᴸ⁺¹⁾. Cost **O(K²L)** (one pass).
- **Backward pass (p. 14–16):** define **δⱼ⁽ˡ⁾ = ∂ℒₙ/∂zⱼ⁽ˡ⁾**. Chain rule through layer l+1: δⱼ⁽ˡ⁾ = Σₖ δₖ⁽ˡ⁺¹⁾ ∂zₖ⁽ˡ⁺¹⁾/∂zⱼ⁽ˡ⁾, and zₖ⁽ˡ⁺¹⁾ = Σᵢ wᵢₖ⁽ˡ⁺¹⁾ϕ(zᵢ⁽ˡ⁾) + bₖ⁽ˡ⁺¹⁾ ⇒ ∂zₖ⁽ˡ⁺¹⁾/∂zⱼ⁽ˡ⁾ = ϕ′(zⱼ⁽ˡ⁾)wⱼₖ⁽ˡ⁺¹⁾. Vector form:
  **δ⁽ˡ⁾ = (W⁽ˡ⁺¹⁾δ⁽ˡ⁺¹⁾) ⊙ ϕ′(z⁽ˡ⁾)** (⊙ = Hadamard, entrywise; both factors ∈ ℝᴷ, *2025 ann.*).
  **Initialization: δ⁽ᴸ⁺¹⁾ = ∂/∂z⁽ᴸ⁺¹⁾ ½(yₙ − z⁽ᴸ⁺¹⁾)² = z⁽ᴸ⁺¹⁾ − yₙ.** Cost O(K²L). (⚠ Typo in the p. 16 figure: δ⁽¹⁾ is printed with ϕ′(z⁽²⁾); it should be ϕ′(z⁽¹⁾), as in the general formula.)
- **Derivatives (p. 17):** **∂ℒₙ/∂bⱼ⁽ˡ⁾ = δⱼ⁽ˡ⁾**, **∂ℒₙ/∂wᵢⱼ⁽ˡ⁾ = δⱼ⁽ˡ⁾ · xᵢ⁽ˡ⁻¹⁾** (matrix form ∂ℒₙ/∂W⁽ˡ⁾ = x⁽ˡ⁻¹⁾(δ⁽ˡ⁾)ᵀ).
- **Backprop algorithm (p. 18):** forward pass (store z⁽ˡ⁾, x⁽ˡ⁾) → backward pass (δ⁽ᴸ⁺¹⁾ = z⁽ᴸ⁺¹⁾ − yₙ, then δ⁽ˡ⁾ recursively) → derivatives. **Overall O(K²L)**: linear in depth, quadratic in width.
- **Vanishing / exploding gradients (p. 19):** the chain rule multiplies L factors → gradients shrink or grow **exponentially** with depth. Remedies: suitable activations (*2025 ann.:* sigmoid saturates → ϕ′ ≈ 0; ReLU doesn't for z > 0), weight normalization, proper initialization, skip connections.
- **Initialization (p. 20–21):** bad init ⇒ vanishing/exploding gradients ⇒ very slow or unstable training. Fix: **control the layer-wise variance** of neurons (**He initialization**). Figure (He et al. 2015, 30-layer ReLU net): "He" ½K·Var[w] = 1 (Var = 2/K) converges, "Xavier" K·Var[w] = 1 (Var = 1/K) stalls — **even a factor 2 in the init scale matters**.
- **Variance-preserving init for ReLU (p. 22):** z⁽ˡ⁾ ∼ 𝒩(0, I_K), wᵢ⁽ˡ⁺¹⁾ ∼ 𝒩(0, σ²I_K), zᵢ⁽ˡ⁺¹⁾ = ReLU(z⁽ˡ⁾)ᵀwᵢ⁽ˡ⁺¹⁾. Want Var[zᵢ⁽ˡ⁺¹⁾] = 1 ⇒ **σ = √(2/K)** (σ² = 2/K). Derivation = lab 8 Problem 2: Var[y] = d σ² E[ReLU(z)²] = d σ² · ½ (ReLU kills half of the mass of z², by symmetry).
- **Batch Normalization (p. 23–27):** batch B = (x₁, …, x_M), zₙ⁽ˡ⁾ = pre-activation of sample n at layer l. Step 1, **per component, over the batch**: z̄ₙ⁽ˡ⁾ = (zₙ⁽ˡ⁾ − μ_B⁽ˡ⁾)/√((σ_B⁽ˡ⁾)² + ε), μ_B = (1/M) Σₙ zₙ, σ_B² = (1/M) Σₙ (zₙ − μ_B)², ε ≥ 0 small (numerical stability). Step 2, learnable **γ⁽ˡ⁾ (scale), β⁽ˡ⁾ (shift) ∈ ℝᴷ**: ẑₙ⁽ˡ⁾ = γ⁽ˡ⁾ ⊙ z̄ₙ⁽ˡ⁾ + β⁽ˡ⁾ (can undo the normalization if needed).
  - **Scale invariance (p. 27):** for ε ≈ 0, **BN(a ⊙ zₙ + b) = BN(zₙ)** for a ∈ ℝᴷ₊, b ∈ ℝᴷ ⇒ **no need for a bias before BatchNorm**.
  - **Inference:** use **fixed** mean/variance (samples may come one at a time): μ̂ = E_B[μ_B], σ̂ = E_B[σ_B] estimated during training, in practice **exponential moving averages**. PyTorch: `model.train()` vs `model.eval()`.
  - Needs **large enough batches**; applied differently for CNNs (per channel).
- **BN results (p. 28):** much faster convergence; much larger learning rates (up to 30×).
- **Layer Normalization (p. 29):** normalize **over the K features of one sample** (instead of over the batch): μₙ = (1/K) Σₖ zₙ(k), σₙ² = (1/K) Σₖ (zₙ(k) − μₙ)²; same γ, β. **No batch dependency → identical at training and inference**; standard in transformers / text.
- **Benefits of normalization (p. 30):** stabilizes activation magnitudes, reduces the impact of init, faster training, larger learning rates, **extra regularization from noisy batch statistics** (BN). Usually inserted after each conv layer, **before the non-linearity**.
- **Recap (p. 31):** SGD + backprop (z⁽ˡ⁾, δ⁽ˡ⁾); careful init controls layer-wise variance; BN/LN stabilize training.

## §B CNNs, residual nets, data augmentation, weight decay, dropout (08b)
- **Why not fully connected (p. 3):** O(K²L) parameters → lots of data needed; ImageNet input 256 × 256 × 3 ≈ 2·10⁵; flattening the image **discards spatial structure**.
- **CNN structure (p. 4, 15):** [convolution + non-linearity → pooling] × several = **feature learning**, then a fully connected network = **classification**. Conv layers are **sparsely connected**; pooling downsamples (typically H × W → H/2 × W/2).
- **Convolution (p. 5–6):** filter f of size K, stride S: **xₙ,ₘ⁽¹⁾ = Σ_{k,l=0}^{K−1} f_{k,l} · x⁽⁰⁾_{nS+k, mS+l}**. Filter entries = learnable weights (like W in an MLP). **Weight sharing**: same filter at every position. **Local connectivity**: output (n, m) depends only on inputs near (nS, mS). **Translation equivariance**: shifted input → shifted output. ⇒ far fewer parameters, shared across locations.
- **Borders (p. 7):** **zero padding** (add zeros around → output same size as input) vs **valid padding** (only where the filter fits → smaller output). General 1-D size: **W_out = ⌊(W_in + 2P − K)/S⌋ + 1** (lab 8 Problem 4).
- **Multi-channel (p. 8–10):** a filter has **as many channels as the input** (+ one bias); output channel = Σ over channels + bias (example 120 − 75 + 205 + 10 = 260). **Several filters → several output channels** (one per filter). Hyper-parameters: size, padding, stride. #params of a conv layer = (K_h·K_w·C_in + 1)·C_out.
- **Conv ↔ FC equivalence (p. 11–12):** every conv layer = an FC layer whose weight matrix is **mostly zero (local connectivity) with many equal blocks (weight sharing)**; conversely every FC layer is a conv layer whose filter covers the whole input (one filter per output unit).
- **Pooling (p. 13):** max pooling / average pooling over a window; **no learnable parameters**; hyper-parameters = size, type, stride.
- **Non-linearity (p. 14):** ReLU after each conv layer (otherwise the stack is linear).
- **Receptive field (p. 15):** area of the input affecting a neuron; **grows with depth** → early layers: low-level features (edges, colours); later layers: high-level (objects).
- **Backprop with weight sharing (p. 16):** run backprop **as if weights were not shared**, then **sum the gradients of all edges sharing a weight**. Reason: g(x, y) = f(x, y, x) ⇒ ∂g/∂x = ∂f/∂x + ∂f/∂z (chain rule).
- **What CNNs learn (p. 17–21):** MNIST: linear model / FC first-layer weights look like blurry digit templates; conv filters look like local stroke/edge detectors. ImageNet (AlexNet): first-layer filters = **edge and colour detectors**, interpretable; later activations detect more complex patterns/objects (not always interpretable). Visualizer: adamharley.com/nn_vis.
- **Residual networks (p. 22–25):** adding layers should not hurt training loss (could learn the identity) — but **deeper plain CNNs are harder to train** (ResNet paper: 56-layer worse than 20-layer, also on training error). **Skip connection: Y = R(X) + X** (R = residual branch, e.g. Conv–Norm–ReLU–Conv–Norm); if size(Y) ≠ size(X), extra op on the skip (e.g. 1×1 conv). Makes **hundreds of layers** trainable; used in almost all modern nets (CNNs, transformers). VGG vs ResNet picture.
- **Data augmentation (p. 26–29):** label-preserving transformation τ: ℝᵈ → ℝᵈ (y_x = y_{τ(x)}), S = S_train ∪ {(τ(xᵢ), yᵢ)}. More data; **invariance to τ**; acts as **regularization**; **task-specific** (rotating too much confuses 6 and 9). Crops, resize, flips, colour distortion, cutout, noise, blur (SimCLR); corruptions (Hendrycks–Dietterich).
- **Weight decay (p. 30–31):** **min ℒ + (λ/2) Σₗ ‖W⁽ˡ⁾‖²_F**, **biases not regularized**. GD step: wₜ₊₁ = wₜ − η∇ℒ − ηλwₜ = **(1 − ηλ)wₜ − η∇ℒ** ("decay"). With BatchNorm: BN(WX) = BN(αWX) for α > 0 ⇒ **no direct regularization effect from WD** (scale-invariant), but the training dynamics change (effective learning rate).
- **Dropout (p. 32–35):** at each training step, **retain each node of layer l with probability p⁽ˡ⁾** (independently per mini-batch element); one SGD step on the random subnetwork. **Test time:** keep all nodes and **scale their outgoing weights by p⁽ˡ⁾** so the expected output matches training. In practice (**inverted dropout**): scale by **1/p⁽ˡ⁾ during training**, nothing at test time. Dropout does not preserve variance → **works poorly together with normalization**.
- **Dropout results (p. 36):** lower test error on MNIST MLPs, but **more iterations to converge** (extra noise).
- **Entangled effects (p. 38–39, Zhang et al. 2017 "rethinking generalization"):** CIFAR-10: all models reach **~100 % train accuracy**; random crop / weight decay add a few test points (Inception 85.8 → 89.1); architecture matters far more (MLP ≈ 50–53 %). ImageNet: removing augmentation/dropout/WD costs points, but no single trick is decisive.
- **Recap (p. 40):** CNN = sparsely connected conv layers, same filter as a sliding window; **data augmentation usually gives a significant gain; weight decay and dropout help, typically less**.

## Notation (new)
| Symbol | Meaning |
|---|---|
| z⁽ˡ⁾ = (W⁽ˡ⁾)ᵀx⁽ˡ⁻¹⁾ + b⁽ˡ⁾ | pre-activation of layer l; x⁽ˡ⁾ = ϕ(z⁽ˡ⁾) |
| δ⁽ˡ⁾ = ∂ℒₙ/∂z⁽ˡ⁾ | backprop error signal at layer l |
| ⊙ | Hadamard (entrywise) product |
| ℒₙ | loss on sample n (½(yₙ − f(xₙ))²) |
| B, M, μ_B, σ_B | mini-batch, its size, batch mean / std (BatchNorm) |
| γ⁽ˡ⁾, β⁽ˡ⁾ | learnable scale / shift of BN and LN (⚠ β also = momentum / Adam parameter in lab 8) |
| f_{k,l}, K, S, P | conv filter entries, filter size, stride, padding (⚠ K = filter size in 08b, width in 08a) |
| R(X) | residual branch, Y = R(X) + X |
| τ | label-preserving augmentation transform |
| p⁽ˡ⁾ | dropout retain probability of layer l |
| ‖W‖_F | Frobenius norm (weight decay) |

## Exam-relevant points / pitfalls
- **Backprop cost Θ(K²L)** — linear in depth, quadratic in width (2016 Q21; 2022 Q31: depth 3L width H vs depth L width 2H → 3LH² < 4LH², TRUE; 2024 Q7: "quadratic in the number of layers" is FALSE). Sparse conv net with k ≪ K inputs per node: **Θ(LKk)** (2017 P9). Training ≈ 3× the multiplications of inference (lab 8 P1).
- **Backprop is just gradient computation**: the problem stays non-convex → no guarantee of a global optimum even with one hidden layer and decreasing step sizes (2019 Q14 False).
- **Know the recursion by heart**: δ⁽ᴸ⁺¹⁾ = z⁽ᴸ⁺¹⁾ − y, δ⁽ˡ⁾ = (W⁽ˡ⁺¹⁾δ⁽ˡ⁺¹⁾) ⊙ ϕ′(z⁽ˡ⁾), ∂ℒ/∂wᵢⱼ⁽ˡ⁾ = δⱼ⁽ˡ⁾xᵢ⁽ˡ⁻¹⁾, ∂ℒ/∂bⱼ⁽ˡ⁾ = δⱼ⁽ˡ⁾. Open "backprop by hand" problems appear (2025 Q47, 7 pts: backward pass through a **LayerNorm** layer, scale invariance LN(ax + b) = LN(x), gradients w.r.t. γ, β; 2018: removing an edge changes the operating point → gradients cannot be inferred).
- **Weight sharing = sum of partial derivatives** (2016 Q23: f(x,…,x) trick, answer 0). Conv layer with M non-zero filter taps has **M parameters** (2016 Q24), vs K² for FC.
- **Initialization:** all weights equal / all zero ⇒ **symmetry**: every neuron of a layer stays identical (2016 Q22 "bad idea"; 2021 Q10; 2020: "set weights exactly to 0" is not a standard technique). Init matters for optimization (2020 Q24 False). ReLU net with inputs in [−1, 0] and weights ~𝒩(10, 0.1), zero bias ⇒ all pre-activations < 0 ⇒ **gradient 0, nothing happens** (2017 P10). 2025 Q50 (5 pts): with symmetric init W_f = W_g, h(x) = f(σ(x)) + g(−σ(−x)) is affine (uses x = (x)₊ − (−x)₊).
- **He init σ² = 2/K** for ReLU — derive it (lab 8 P2): E[ReLU(z)²] = ½ for z ∼ 𝒩(0, 1).
- **BatchNorm at inference uses fixed (EMA) statistics, not the current batch** (2024 Q7). Normalization does **not** make arbitrary init fine (2024 Q7). BN/LN are invariant to positive scaling and shift of their input.
- **CNN shape/parameter bookkeeping** (2024 Q6): 32×32×3 → conv (3,3,16) no pad → 30×30×16 → maxpool 2 → 15×15×16 → conv (4,4,32) → 12×12×32 → pool → 6×6×32 → **the first FC layer (6·6·32·128) has the most parameters; pooling has none**.
- **Conv as a sparse matrix** (2022 Q17): 3×3 conv, 10→10 channels, 10×10 input, padding 1 → sparsity of A ≈ **92.16 %** (count connected input locations per output location: interior 9, edges 6, corners 4, out of 100). A 1-D conv with zero-padding is a linear map = circulant-like matrix ⇒ an MLP can represent a CNN (2020 Q10).
- **Receptive field**: 1×1 conv does **not** enlarge it (2022 Q32 False). Formula for a stack: **r = 1 + Σⱼ (K⁽ʲ⁾ − 1) Πᵢ<ⱼ S⁽ⁱ⁾** (padding irrelevant; lab 8 P4). With self-attention in the stack the receptive field is the whole sequence T (2025 Q11).
- **Regularizers vs optimizers** (2025 Q12): horizontal flip, weight decay, dropout are regularization; **Adam is not**. Dropout, data augmentation, L2, optimizer tuning can all improve generalization (2021 Q11). Data augmentation can make CNNs less sensitive to rotations (2024 Q7 True).
- **Adam is invariant to rescaling the gradient** (constant gradient c: w⁽ᵗ⁾ = −ηt, independent of c); SGDM w⁽ᵗ⁾ ∝ c. Adam stores 2 extra values per parameter, SGDM 1 (lab 8 P3). Momentum reduces gradient variance (2025 Q44, open).
- **Dropout test-time scaling by p** (or 1/p at train time) — know why (expected activation).

## Not exam material / lower priority
- ImageNet/MNIST visualizations (p. 17–21 of 08b), BN results plot, VGG/ResNet architecture picture, the Zhang et al. tables (message only: tricks help a bit, architecture/augmentation more).
- Spherical-motion dynamics of WD + BN (cited paper).

## Exercises mentioned
- Lab 8 (`labs/ex08/`, Thu 2026-11-05; sheet + notebook identical to 2025): **P1** compute/memory of forward vs forward+backward; **P2** variance-preserving init for ReLU (σ = √(2/d)); **P3** Adam vs SGD-momentum (memory, constant-gradient trajectory); **P4** conv output size and receptive field; **P5** PyTorch: MLP vs CNN on shifted / scrambled MNIST, ResNet blocks. Details in `docs/labs.md`.

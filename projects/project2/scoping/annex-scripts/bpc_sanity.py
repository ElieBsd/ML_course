"""Sanity check (not project code): BPC-like synthetic world.
Compares scores (Hamming, PLL, masked Hamming, LMP-weighted, tempered, oracle LRT)
and threshold calibration (analytic BPC vs empirical quantile) with/without
image-level overdispersion. Works directly on per-pattern counts (D_w, L_w)."""
import numpy as np


rng = np.random.default_rng(0)
NP = 512
L = 100  # occurrences per pattern per template (approx)
logit = lambda p: np.log(p / (1 - p))
expit = lambda z: 1 / (1 + np.exp(-z))

P_true = 10 ** rng.uniform(-4, np.log10(0.6), NP)          # original codebook
Q_true = np.clip(P_true + 0.1 * np.sqrt(P_true) * (1 - 2 * P_true), 1e-6, 0.99)  # fake codebook


def sample_counts(p, n, sigma):
    """n images; image-level logit shift ~ N(0, sigma^2) (overdispersion)."""
    s = rng.normal(0, sigma, size=(n, 1)) if sigma > 0 else np.zeros((n, 1))
    pn = expit(logit(p)[None, :] + s)
    Lw = rng.poisson(L, size=(n, NP))
    D = rng.binomial(Lw, pn)
    return D, Lw


def fake_counts(n, sigma):
    s = rng.normal(0, sigma, size=(n, 1)) if sigma > 0 else np.zeros((n, 1))
    qn = expit(logit(Q_true)[None, :] + s)
    Lw = rng.poisson(L, size=(n, NP))
    return rng.binomial(Lw, qn), Lw


def scores(D, Lw, P, Q=None):
    # all scores oriented: larger = more "fake-like"
    out = {}
    out["hamming"] = D.sum(1) / Lw.sum(1)
    pll = (D * np.log(P) + (Lw - D) * np.log(1 - P)).sum(1)
    out["-PLL"] = -pll
    m = P <= 0.01
    out["masked_dH(mu=.01)"] = D[:, m].sum(1) / Lw[:, m].sum(1)
    w = (1 - 2 * P) / (P * (1 - P))
    S = (w * (D - Lw * P)).sum(1)
    V = (w ** 2 * Lw * P * (1 - P)).sum(1)
    out["LMP_z"] = S / np.sqrt(V)
    w2 = P ** -0.5
    out["tempered(g=.5)_z"] = (w2 * (D - Lw * P)).sum(1) / np.sqrt((w2 ** 2 * Lw * P * (1 - P)).sum(1))
    if Q is not None:
        out["oracle_LRT"] = (D * np.log(Q / P) + (Lw - D) * np.log((1 - Q) / (1 - P))).sum(1)
    return out


def run(sigma, n_enroll=50, n_cal=300, n_test=500):
    De, Le = sample_counts(P_true, n_enroll, sigma)
    P_hat = (De.sum(0) + 0.5) / (Le.sum(0) + 1.0)           # Jeffreys-smoothed codebook
    Dc, Lc = sample_counts(P_true, n_cal, sigma)
    Do, Lo = sample_counts(P_true, n_test, sigma)
    Df, Lf = fake_counts(n_test, sigma)
    sc_c, sc_o, sc_f = (scores(a, b, P_hat, Q_true) for a, b in [(Dc, Lc), (Do, Lo), (Df, Lf)])
    print(f"\n=== sigma(image logit shift) = {sigma} ===")
    print(f"{'score':22s} AUC    Perr_min  Pfa@Pmiss=1%(emp.thr)  realized Pmiss")
    for k in sc_o:
        o, f, c = sc_o[k], sc_f[k], sc_c[k]
        thr = np.quantile(c, 0.99)                           # threshold from calibration originals
        pfa = np.mean(f <= thr); pmiss = np.mean(o > thr)
        allv = np.sort(np.concatenate([o, f]))
        perr = min((np.mean(o > t) + np.mean(f <= t)) / 2 for t in allv)
        auc = np.mean(f[:, None] > o[None, :])
        print(f"{k:22s} {auc:.4f} {perr:8.4f}   {pfa:8.4f}               {pmiss:.4f}")
    # analytic BPC threshold for LMP_z at Pmiss = 1% (assumes independence)
    z = 2.3263478740408408  # Phi^-1(0.99)
    print(f"analytic LMP threshold z={z:.2f}: realized Pmiss on test originals = {np.mean(sc_o['LMP_z'] > z):.4f} (nominal 0.01)")


for sigma in [0.0, 0.2, 0.4]:
    run(sigma)

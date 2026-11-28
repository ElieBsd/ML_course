> Note (FR) : audit détaillé rédigé en anglais par un sous-agent le 2026-11-08, vérifié par sondage. Les clones cités se trouvaient dans un dossier temporaire de session (`<scratchpad>`) qui n'est pas conservé ; pour les refaire : `git clone https://github.com/sip-group/snf-it-dis-code` et les projets de `gitlab.unige.ch/sip-group`. Ne pas exécuter ce code sans l'avoir lu (voir `shutdown -h now`).

# SIP group CDP code audit (snf-it-dis-code, snf-it-dis, UNIGE GitLab)

Audit date: 2026-11-08. Read-only audit: no downloaded code, notebook, script or installer was executed.
Notebooks were read by parsing their JSON (cells and saved outputs) with a small reader script kept outside the clones.
Auxiliary material (API responses, notebook dumps, decoded notebook figures, arXiv 2212.07326 PDF + text used for the paper-vs-code check) is in `<scratchpad>/code/_audit_aux/{net,tools,nbimg}` (not kept).

Legend: **[V]** = verified by reading the file/line or the API response. **[I]** = inferred (reasoning about library semantics or naming, not executed).
Paths below are relative to the clone roots unless absolute.

Clone locations (all under `<scratchpad>/code/`):

| Clone | Source | HEAD | Commits | Shallow? |
|---|---|---|---|---|
| `snf-it-dis-code/` | github.com/sip-group/snf-it-dis-code | `6d25f42` 2023-06-23 (Roman Chaban) | 5 | no (full) |
| `snf-it-dis/` | github.com/sip-group/snf-it-dis | `ddb6be9` 2023-06-12 (Yury Belousov) | 19 | no |
| `gitlab/digital-twin/` | gitlab.unige.ch/sip-group/digital-twin | `413d5cb` 2023-08-15 | 7 | no |
| `gitlab/cdp_unsupervised_ad/` | gitlab.unige.ch/sip-group/cdp_unsupervised_ad | `ebc011f` 2023-10-13 "Major refactor" | 1 | no |
| `gitlab/cdp_supervised_ad/` | gitlab.unige.ch/sip-group/cdp_supervised_ad | `fcdeb48` 2022-11-03 | 228 | unshallowed |
| `gitlab/cdp-ml-fakes/` | gitlab.unige.ch/sip-group/cdp-ml-fakes | `ba4a2d8` 2021-12-10 | 3 | no |
| `gitlab/Mobile-authentication-of-CDP/` | gitlab.unige.ch/sip-group/Mobile-authentication-of-CDP | `b74adbb` 2022-12-06 | 34 | no |
| `gitlab/clonability-of-printable-graphical-codes/` | gitlab.unige.ch/sip-group/... | `5613f5f` 2019-05-04 | 19 | no |
| `gitlab/snf-it-dis/` | gitlab.unige.ch/sip-group/snf-it-dis | `ddb6be9` (identical to GitHub) | 19 | no |
| `gitlab/stochastic-digital-twin/` | gitlab.unige.ch/sip-group/stochastic-digital-twin | none | 0 (empty repo, git warned "cloned an empty repository") | n/a |

---

## 1. Repository overview

### 1.1 GitHub organisation `sip-group`

`curl -s https://api.github.com/orgs/sip-group/repos?per_page=100` returned HTTP 200 with **exactly 2 public repos** [V]:

| Repo | Description | Created | Last push | Language | License (API) | Stars |
|---|---|---|---|---|---|---|
| snf-it-dis-code | (none) | 2023-06-23 | 2023-06-23 | Jupyter Notebook | none | 1 |
| snf-it-dis | "The master repository of SNF IT DIS project" | 2021-10-04 | 2023-06-13 | none | none | 0 |

No other CDP repo under the GitHub org. `GET /repos/sip-group/snf-it-dis-code/license` returns 404 (no license detected) [V].
Languages API for snf-it-dis-code: Jupyter Notebook 2,410,733 B, Python 639,331 B, Shell 16,693 B [V]; snf-it-dis: `{}` (README/PNG only) [V].

### 1.2 `snf-it-dis-code` (GitHub)

- **Commits**: 5, all by Roman Chaban on 2023-06-23 (21:53 to 22:24 +0200) [V]. It is a snapshot/aggregation, not the development history:
  commit `72b44fb` "Initial commit" stored 9 sub-projects as **gitlinks (submodules, mode 160000)** pointing to GitLab commits (e.g. `cdp_unsupervised_ad` → `6322a6b`, `cdp_supervised_ad` → `fcdeb48`, `mobile-authentication-of-CDP` → `b74adbb`); commit `9ddcf08` "Added repositories" replaced them by plain files; `abbb277` did the same for `mobile-authentication-of-CDP` [V: `git ls-tree`].
  There is no `.gitmodules`, no `.gitattributes`, **no Git LFS pointers** (grep for `version https://git-lfs` found nothing) [V].
- **License**: **no license file at repo root**. Only `Bottlenecks-CLUB/LICENSE.md` = MIT ("Copyright (c) 2020-2021 Behrooz Razeghi and Amir Atashin") which covers that non-CDP sub-folder only [V]. Every CDP sub-project has **no license file** [V]. Default copyright therefore applies (all rights reserved) [I]: reuse in a course project needs explicit permission from SIP (likely easy since SIP hosts the project, but get it in writing).
- **Size**: 278 files, 40 MB checkout; 17,383 lines of `.py` [V]. Largest file: `cdp_unsupervised_ad/src/scores.json` (25.5 MB, precomputed ROC curves) [V].
- **Top-level structure** (depth 2, abbreviated) [V]:

```
snf-it-dis-code/
├── README.md                      list of papers + folder/GitLab/article links
├── datasets/                      copy of snf-it-dis/datasets (byte-identical, diff -rq empty)
│   ├── indigo1x1base/  indigo1x1variability/  indigomobile/
├── pattern-reliability/           Tutt et al. "Mathematical model of PI channel" (codebook / BPC) ← key
│   ├── lib/ (Dataset_cdp.py, Dataset_cdp_phone.py, cdp_metrics.py, predictor_functions.py)
│   ├── measure_codebook.py/.ipynb, measure_metrics.py, measure_weighted_metrics.ipynb,
│   ├── compare_metrics.ipynb, binarization_investigation.ipynb, merge_all_missing_files.ipynb,
│   ├── find_missing_samples.py, download_script.sh, measure_codebooks.sh, measure_metrics.sh
├── cdp-ml-fakes/                  Chaban et al. WIFS 2021 (U-Net template estimation attack + SVM auth), TF/Keras
│   ├── estimation/ (libs/, train_estimator.py, test_estimator.py, configuration.yml)
│   └── authentication/ (metrics.py, svms.py)
├── cdp_supervised_ad/             Pulfer et al. ICIP 2022 (ResNet-18 supervised), PyTorch
│   ├── configurations/{ICIP,mobile,synthetic}/*.json, scripts/*.sh
│   └── src/ (main.py, simple.py, results_summary.py, data/, models/, losses/, utilities/, configuration/)
├── cdp_unsupervised_ad/           Pulfer et al. WIFS 2022 (t2x print estimation, one-class), PyTorch
│   ├── confs/{efficiency,mobile,wifs}/*.json, scripts/*.sh
│   └── src/ (main.py, get_results.py, scores.json, data/, models/, utils/)
├── mobile-authentication-of-CDP/  Taran et al. WIFS 2021 (iPhone XS, supervised + one-class), TF/Keras
├── clonability-of-printable-graphical-codes/  Taran et al. ICASSP 2019 (FC/BN nets), PyTorch (old)
├── Bottlenecks-CLUB/              TIFS 2023, info-theoretic privacy (TF), not CDP
├── IB-semi-supervised-classification/  Entropy 2020 (Keras), not CDP
├── multi-channel-KDA/             EURASIP JIS 2020 adversarial defence, not CDP
└── defending-adversarial-attacks-by-RD/  CVPR 2019 adversarial defence, not CDP
```

- **README summary** (`README.md`, 54 lines) [V]: "The main repository of SNF project: Information-theoretic analysis of deep identification systems (No. 200021_182063)". Lists 3 datasets and 10 papers with links "Folder / GitLab / Article". Notable:
  - line 15-18: "**Digital twins of physical printing-imaging channel**, WIFS 2022 → Folder `./digital-twin`" - **that folder does not exist** in the repo [V: `ls` fails]; code only on GitLab.
  - line 19-22: "**Mathematical model of printing-imaging channel for blind detection of fake copy detection patterns**, WIFS 2022 → Folder `./pattern-reliability/`, GitLab `[]()` (empty link)" [V]. The pattern-reliability code is **not on GitLab** (absent from the GitLab project list) [V].

### 1.3 `snf-it-dis` (GitHub; identical to GitLab copy)

- 19 commits, 2021-10-04 → 2023-06-12; authors Roman Chaban/romaroman, Olga Taran, Yury Belousov [V].
- **No license file** [V]. Datasets carry a custom "Usage" clause (academic only, see §3).
- Content: `README.md` + `datasets/{indigomobile,indigo1x1base,indigo1x1variability}/README.md` + `datasets/indigo1x1base/data_amount.png` (5 files) [V]. No code.
- README: same paper list as snf-it-dis-code but each title links directly to its GitLab repo (lines 12-21) [V]. Commit `74ae5e5` (2023-06-12) "replace absolute paths with relatives ones" only edited README links and commented out the note "the data set will be released on December 2021 after WIFS 2021 public presentation" (README line 7) [V].

### 1.4 UNIGE GitLab `sip-group`

Exactly what happened [V]:
- `curl -s -m 20 https://gitlab.unige.ch/api/v4/groups/sip-group/projects` → **HTTP 200**, 0.8 s, JSON list. With `include_subgroups=true&per_page=100`: header `X-Total: 12`, `X-Total-Pages: 1`. `/groups/sip-group/subgroups` → `[]`. Group "Stochastic information processing group", visibility public, created 2022-09-26.
- `curl -L https://gitlab.unige.ch/sip-group` (web page) → **HTTP 200**, 23,679 B HTML, title "Stochastic information processing group · GitLab", user-logged-out view.
- All 12 projects are public:

| GitLab id | Path | Description | Created | Last activity | In GitHub snapshot? |
|---|---|---|---|---|---|
| 6239 | cdp_unsupervised_ad | "Unsupervised anomaly detection for Copy Detection Patterns (CDP)." | 2022-03-22 | 2023-10-13 | yes, but older version (see §2.4) |
| 8960 | stochastic-digital-twin | none | 2023-09-26 | 2023-09-26 | no; **empty repository** (tree API: 404 "Tree Not Found") |
| 6572 | digital-twin | "Implementation of 'Digital twins of physical printing-imaging channel' paper" | 2022-06-16 | 2023-08-15 | **no (missing on GitHub)** |
| 6867 | snf-it-dis | master repo | 2022-09-26 | 2023-06-12 | identical |
| 8646 | IB-semi-supervised-classification | | 2023-06-12 | 2023-06-12 | yes |
| 8645 | Bottlenecks-CLUB | | 2023-06-12 | 2023-06-12 | yes |
| 8644 | cdp-ml-fakes | WIFS 2021 ML attack | 2023-06-12 | 2023-06-12 | identical (`diff -rq` empty) |
| 8643 | Mobile-authentication-of-CDP | WIFS 2021 mobile | 2023-06-12 | 2023-06-12 | identical except GitLab has `data/README.md` (1 byte, empty) |
| 8642 | multi-channel-KDA | | 2023-06-12 | 2023-06-12 | yes |
| 8641 | defending-adversarial-attacks-by-RD | | 2023-06-12 | 2023-06-12 | yes |
| 8638 | clonability-of-printable-graphical-codes | | 2023-06-12 | 2023-06-12 | identical |
| 5663 | cdp_supervised_ad | | 2021-11-19 | 2022-12-01 | identical to HEAD `fcdeb48` |

GitLab languages API: digital-twin `{"Python":98.6,"Shell":0.77,"TeX":0.63}`, cdp_unsupervised_ad `{"Python":100.0}` [V].
I cloned the 8 CDP-related ones (table at top). The 4 non-CDP ones were not cloned (already in the GitHub snapshot).

### 1.5 Related public repos outside `sip-group` (GitHub search, metadata only)

`GET /search/repositories?q="copy detection pattern"` → 11 hits [V]. Relevant ones (not cloned, not audited line by line; metadata + README via API):

| Repo | What | Last push | License |
|---|---|---|---|
| taranO/Mobile-authentication-of-CDP | upstream of the mobile code | 2022-12-06 | none |
| romaroman/cdp-ml-fakes | upstream of cdp-ml-fakes | 2021-12-10 | none |
| **romaroman/cdp-synthetics** | "Code used in WIFS2024 paper" (package `cdpsynt`, pix2pix in PyTorch Lightning, Hydra config; README asks for `requirements.txt` which is absent from the tree) | 2025-02-19 | none |
| **romaroman/cdp-synthetics-dataset** | README only: WIFS 2024 dataset "Assessing the Viability of Synthetic Physical Copy Detection Patterns on Different Imaging Systems"; download link `https://sipcloud.unige.ch/index.php/s/LXocbF8LaBPJyrY` | 2025-02-19 | none |
| **IvanOleksiyuk/cdp-dual-synthetics** | ICIP 2026 "Authentication of Copy Detection Patterns via Cross-Camera Dual-Synthetic Referencing" (Oleksiyuk, Chaban, Voloshynovskiy); Snakemake + Lightning pipeline, unit/integration tests, "all 7 imaging devices"; uses the WIFS 2024 dataset | 2026-08-27 | **MIT** |

Also returned by the search: `ElieBsd/ML-2026-Project2` (the student's own repo; not opened). Zenodo API searches ("copy detection patterns", "Voloshynovskiy", "Indigo mobile CDP", "printing imaging channel") found **no CDP dataset** [V].

---

## 2. `snf-it-dis-code`, sub-project by sub-project

### 2.1 `pattern-reliability/` (Tutt et al., codebook / BPC, "pattern reliability" mask) ← most important

**Identity.** README title is "# Predictor patent project" and says "This repository contains all codes and simulations used in the project of the TIFS paper on pattern-based authentication" (`README.md` lines 1-5) [V]. `download_script.sh` line 8: "downloads the datasets required for predictor patent on Gallager server" [V]. The top README attributes the folder to the WIFS 2022 paper "Mathematical model of printing-imaging channel for blind detection of fake copy detection patterns" (Tutt, Taran, Chaban, Pulfer, Belousov, Holotyak, Voloshynovskiy; arXiv 2212.07326) [V]. So: WIFS 2022 method + unpublished "TIFS" extension to mobile phones, apparently tied to a patent [I]. The thesis' "binary pattern codebook (BPC)" is, by its definition, this codebook [I: name not used in the code; the code says "codebook", "predictor"].

**Files** [V]:

| File | Lines/size | Role |
|---|---|---|
| `lib/predictor_functions.py` | 462 lines | codebook training (`train_codebook`, `batch_train_codebook`, per-sample variants), `predict`, `pool_predict`, `apply_otsu_threshold`, `batch_otsu` |
| `lib/cdp_metrics.py` | 174 lines | masked metrics: MSE, L1, Hamming, Pearson, non-centred Pearson, two log-likelihood scores |
| `lib/Dataset_cdp.py` | 149 lines | `DatasetCDP` (torch `Dataset`) for iPhone/Samsung data |
| `lib/Dataset_cdp_phone.py` | 205 lines | older `Dataset_cdp` class (scanner/iphone/samsung) |
| `measure_codebook.py` | 116 lines | CLI: trains codebooks on originals and on fakes, saves P_b as JSON |
| `measure_metrics.py` | 241 lines | CLI: loads codebook, builds masks for 37 thresholds μ, computes 5 metrics, ROC/AUC, saves JSON |
| `measure_codebooks.sh` / `measure_metrics.sh` | 17 lines each | parameter sweeps |
| `measure_codebook.ipynb` | 19 cells | notebook version of codebook training + plot |
| `measure_weighted_metrics.ipynb` | 43 cells, 1.45 MB | notebook version of masked metrics, ROC, P_e vs μ (with saved figures) |
| `compare_metrics.ipynb` | 20 cells | loads saved results across datasets/runs/seeds |
| `binarization_investigation.ipynb` | 18 cells | Otsu threshold statistics, mean intensities |
| `merge_all_missing_files.ipynb` | 7 cells | merges `removed_iphone.csv` + `removed_samsung.csv` → `removed.csv` |
| `find_missing_samples.py` | 67 lines | lists missing sample IDs per folder |
| `download_script.sh` | 205 lines | `scp` from `gallager.unige.ch` (needs SSH key) |
| `requirements.txt` | 9 lines | see below |

**Math implemented** (verified line by line) [V]:

1. *Estimator x → t̃* (`apply_otsu_threshold`, `predictor_functions.py` 392-420; `batch_otsu` 423-452): global Otsu threshold per image (`skimage.filters.threshold_otsu`), then if `block_size == 3` a 3×3 **majority vote** per symbol (`y_blocks.sum(-1).sum(-1) > 4.5`, line 416); if `block_size == 1` just the Otsu binary image (line 410-412). Only block sizes 1 and 3 are supported (assert line 406).
2. *Codebook estimation* (`train_codebook`, lines 12-88): for every interior symbol (no padding: loops `v in range(H-2)`, `h in range(W-2)`, lines 61-82), the 3×3 template neighbourhood ω is flattened row-major into a 9-character bit string (`''.join(str(e) for e in code_array*1)`, line 67; top-left = most significant bit). It appends `error = 1[t_center ≠ t̃_center]` to `local_stat['error'][ω]` and `distr = t̃_center` to `local_stat['distr'][ω]`. Then (lines 84-86) `local_prob['error'][ω] = mean(...)` = **P_b(ω) = P(T̃ ≠ T | ω)** and `local_prob['distr'][ω] = mean(...)` = **P(ω) = P(T̃ = 1 | ω)**. |Ω| = 2⁹ = 512. This is exactly Algorithm 1 and eqs. (5)-(6) of arXiv 2212.07326 (paper text extracted with pdftotext) [V].
   Unseen neighbourhoods give `np.mean([]) = NaN` (with a RuntimeWarning) [I], which `measure_codebook.py` writes into JSON as `NaN`.
   `batch_train_codebook` (91-155) splits the batch over `nb_cores` processes (`multiprocessing.Pool.starmap`) and pools the lists.
3. *Prediction* (`predict`, 304-345): pads the template with constant **1** on each side (line 324, `np.pad(..., constant_values=1)`, i.e. "white padding" in image convention, the paper's second border option), takes every 3×3 window, converts it to an integer `int(code, 2)` and looks up `local_prob[code]` (line 335). So `local_prob` must be a **512-array indexed by integer**, not the dict returned by `train_codebook`; `measure_metrics.py` passes the JSON list (line 86) [V]. Output = per-symbol map P_b(ω_ij) (or P(ω_ij) if the 'distr' codebook is passed).
4. *Attention mask ("pattern reliability")* (`measure_metrics.py` line 165): `w = (P_b(ω_ij) <= μ)`; 37 thresholds μ = {1..9}×{1e-4,1e-3,1e-2,1e-1} plus 1.0 (lines 63-64).
5. *Metrics on masked pixels* (`cdp_metrics.batch_metric`, lines 10-77): template optionally upsampled by `k` with `np.repeat` (line 44), mask upsampled the same way, both flattened, `np.ma` masked arrays. Metrics:
   - `mse` = mean (u−v)², `l1` = mean |u−v|, `dhamm` = mean XOR (Hamming distance / number of kept symbols), `pcor` = Pearson correlation, `nc_pcor` = E[uv]/(σ_u σ_v) (non-centred), lines 93-120.
   - `lls` (line 80-83) = −mean log(1 − |u − v| + ε); in `measure_metrics.py` lines 147-150 `u = (1−P_b)·t + P_b·(1−t)` (= P(ω), since the centre symbol is part of ω) and `v = t̃` (Otsu-binarised probe). This is the **negative mean of the paper's eq. (7)** log P(T̃ = t̃ | T) = Σ log(1 − |t̃_ij − P(ω_ij)|), restricted to reliable symbols [V+I].
   - `lls2` (86-90) = Bernoulli cross-entropy −mean[v log u + (1−v) log(1−u)] (not used by the scripts).
   - Docstring lists `'ssim'` (line 18) but **SSIM is not implemented** [V].
   - Optional `mode` 'normalize' (z-score) or 'stretch' (min-max) on masked vectors (129-159); not applied to lls/lls2/dhamm (line 59).
6. *Decision and evaluation* (`measure_metrics.py` 177-195): `y_true` = 1 for originals, 0 for fakes; `sklearn.metrics.roc_curve`; for distance metrics (all but pcor) the stored curve is `(1−fpr, 1−tpr, γ)` i.e. (P_fa, 1−P_miss) for the rule "original if score ≤ γ". AUC = `roc_auc_score(y_true, score)` **without flipping**, so for lls/dhamm/mse/l1 the saved AUC equals 1 − AUC (a good detector shows AUC ≈ 0) [V+I]. The notebook computes P_e = (1 + fpr − tpr)/2 = (P_fa + P_miss)/2 and takes its minimum over γ, then plots min P_e vs μ (`measure_weighted_metrics.ipynb` cells 40-41) [V].

**Saved notebook outputs** (decoded PNGs, not re-run) [V]: `measure_codebook.ipynb` cell 16 plots P_b(ω) for originals vs fakes (Samsung run 1, 500 samples): values from ~1e-4 up to ~1 depending on ω, fakes slightly higher. `measure_weighted_metrics.ipynb` cell 41 (Samsung → Samsung, run 1, 50 training samples, 500 test): min P_e ≈ 0.07 for lls and dhamm at μ ≈ 4e-3 to 6e-3, versus ≈ 0.12-0.28 at μ = 1 (no mask); mse stays ≈ 0.21-0.3. Cell 23 shows phone images are already at **template resolution (1 pixel per symbol)**, consistent with `block_size=1` and `k=1`.

**Dataset layout expected** [V]:
- `lib/Dataset_cdp.py` (used by both `.py` scripts):
  - root `src_path = "/media/tuttj/phd_data/datasets/2023_Indigo_1x1_mobile"` (line 8)
  - templates: `<root>/orig_templates/rcod/` (line 35)
  - originals: `<root>/orig_phone/HPI55_printdpi812.8_printrun1_session1_InvercoteG/{iPhone12Pro|SamsungGN20U}_run{1..6}_ss100_focal12_apperture1/{rcod|rcod_hist}/` (lines 9, 36-37, 59-66)
  - fakes: `<root>/fake_phone/HPI55_printdpi812.8_printrun1_session1_InvercoteG_EHPI55/<same device folder>/{rcod|rcod_hist}/` (line 10)
  - files: `<ID zero-padded>.tiff` or `.png`, IDs 1..1440; the pad width is taken from the first file found (lines 71-83; `find_missing_samples.py` uses 6 digits, e.g. `000001.tiff`)
  - `<root>/removed.csv`: one line of comma-separated IDs to drop (lines 85-98)
  - images read with `cv2.imread(path, -1)`, uint8/uint16 scaled to [0,1] float32, BGR→gray if 3 channels (113-124).
- `lib/Dataset_cdp_phone.py` (older): `<root>/templates`, `<root>/{iphone|samsung}/run_{k}/{original|fake}` (lines 41-49), `removed.csv` with one line per run (109); optional scanner histogram matching to sample 12 (152-172) and `img[::3, ::3]` for U-Net estimates (175).
- `download_script.sh` (target layout = the one above): from `gallager.unige.ch:/ndata/chaban/cdp/images/d1_ps1_dens0.5_rep1` (lines 71-72): `orig_template/rcod` (122), scanner `orig_scan/HPI55_printdpi812.8_printrun1_session1_InvercoteG/scanrun1_scandpi2400/rcod` and `fake_scan/..._EHPI55/scanrun1_scandpi2400/rcod` (135-136), phones `.../iPhone12Pro_run${run}_ss100_focal12_apperture1/rcod` and `.../unet_estimation` (161-164), Samsung (189-192).
- Naming decoded [I, consistent with the WIFS-2024 dataset README §3]: `HPI55` = printer HP Indigo 5500, `printdpi812.8`, `printrun1`, `session1` = printing session, `InvercoteG` = paper, `EHPI55` = fakes made from templates estimated on HPI55 prints; `ss100_focal12_apperture1` = phone capture settings; `rcod` = registered/cropped code.
- Sample counts seen in outputs [V]: `binarization_investigation.ipynb` cell 8: 1145 usable samples for scanner run 1, iPhone run 1, Samsung run 1 (out of 1440), and 574 for scanner run 0 (out of 720); `merge_all_missing_files.ipynb` cell 4: 203 IDs in the merged `removed.csv`. Scanner images are 684×684 (`reshape([-1,684**2])`, cell 10) = 3 × 228 [V]; the paper states templates are 228×228 symbols and scans 684×684, k = 3 [V].

**Hard-coded paths** [V]: `README.md` 57-71 (`gallager.unige.ch`, `/ndata/chaban/cdp/images/d1_ps1_dens0.5_rep1`, scanner `session0`), `lib/Dataset_cdp.py:8`, `lib/Dataset_cdp_phone.py:17` (`/media/tuttj/phd_data/datasets/2023_Indigo_1x1_mobile`), `find_missing_samples.py:4` (`/media/tuttj/phd_data/datasets/pattern_reliability_tifs_2023_hist_matched`) and :37 (`2023_Indigo_1x1_mobile`, `excluded_roman.txt`), `binarization_investigation.ipynb` cell 3 (`/media/tuttj/phd_data/datasets/pattern_reliability_tifs_2023/scanner/run_1/original/`), `merge_all_missing_files.ipynb` cell 1, `download_script.sh:71-72`. Outputs go to relative `results/` (gitignored, `.gitignore` line 1).

**Hyperparameters / configs** [V]: training samples `-n` (sweep 1..100 in `measure_codebooks.sh` line 5; 50 in `measure_metrics.sh` line 10; 500 in `measure_codebook.ipynb` cell 6), test = next 500 samples of the same seeded permutation (`measure_metrics.py:112`), seeds 0-4 (codebooks) and 1,4,5 (metrics), runs 1-6, 8 cores, Otsu with `block_size=1` for phones, metrics `['lls','dhamm','mse','l1','pcor']` (line 62), μ grid (63-64), histogram-matched images (`hist_match=True`, lines 59 and 95).

**Dependencies** (`requirements.txt`) [V]: matplotlib, numpy, `opencv-python==4.6.0.66`, `Pillow~=8.2.0`, `scikit-image~=0.18.1`, `scikit-learn==1.1.2`, `torch==1.12.1`, `torchvision==0.13.1`, `tqdm~=4.59.0`. Torch is only used for `Dataset`/`DataLoader`. Notebooks report kernel Python 3.10.6 (two of them claim 2.7.6 in metadata but use f-strings, so the metadata is wrong) [V].

**Bugs and inconsistencies** [V unless marked]:
- `predictor_functions.py:462`: `batch_train_codebook(template, target, poolsize=10, ...)` but the signature has `nb_cores` (line 91) → TypeError if the module is run as a script.
- API drift: notebooks call `batch_train_codebook(..., poolsize=...)` (`measure_codebook.ipynb` cell 14, `measure_weighted_metrics.ipynb` cell 18), `pool_predict(..., poolsize=10)` returning **two** outputs `t_pred, biterror_pred` (cell 22), while the current lib takes `nb_cores` and returns one array; `binarization_investigation.ipynb` imports `Dataset_cdp` from `lib.Dataset_cdp` where the class is now `DatasetCDP`. The notebooks were run against an older lib and **will not run** with the committed one.
- `measure_weighted_metrics.ipynb`: cell 29 creates keys `round(t,8)` but cell 32 writes `measures[metric][f'thresh_{t}']`; mask there is `(P_b < t) & (P_b > 1e-5)` (cell 32), i.e. it also **drops the most reliable symbols**, unlike the script (`<= μ`) and the paper (`P_b < μ`).
- `Dataset_cdp_phone.py`: allows `dataset_name='scanner'` (line 56) but `name_dict` has no `x_scanner`/`f_scanner` keys (41-49) → KeyError; `load_unet=True` adds keys `t_x`, `t_f` with no matching `name_dict` entries → KeyError. The WIFS-2022 scanner pipeline (k = 3, majority vote) is therefore **not runnable from the committed code**.
- `Dataset_cdp.py:_check_format` (71-83) calls `exit(0)` if the first listed file is not `.tiff`/`.png` (e.g. a `.DS_Store`).
- `predict()` uses `.squeeze()` without axis (line 325) → wrong shapes for a batch of 1 sample [I].
- `cdp_metrics.batch_metric` creates a new `mp.Pool` on every call (line 63), called 37 μ × 5 metrics × 2 classes times per run [V]; pure-Python triple loops in training/prediction (~51k symbols per 228² template) [V]: slow but fine for 50-500 samples [I].
- AUC not flipped for distance metrics (see point 6 above); μ and γ are chosen on the **test** set (min P_e), whereas the paper fixes the threshold on a 100-sample validation set (paper §III-A step 4, §IV-A) → optimistic numbers [V+I].
- Naming inconsistencies: `orig_templates/rcod` (`Dataset_cdp.py:35`) vs `orig_template/rcod` (`download_script.sh:122`); scanner `session0` (README 62-63) vs `session1` (`download_script.sh:135-136`).
- `measure_metrics.sh:17` ends with **`shutdown -h now`** (uncommented; it is commented in `measure_codebooks.sh:17`).
- Missing files: README references `predictor_algorithm.png` (line 7), `visualize_codebooks.iypnb` (line 20, typo) and `visualize_metrics.ipynb` (line 31); none are in the repo. `results/` is gitignored, so no trained codebook or result JSON is shipped.
- No sampling routine: nothing draws synthetic t̃ from the codebook (see §5a).

**Code quality**: small, readable, docstrings on every lib function, no tests, no packaging, heavy hard-coding of paths/devices/runs, duplicated verbose/non-verbose loops [V].

**Verdict**: **adapt** (core math is right and small). Concretely: keep the logic of `train_codebook`/`predict`/`apply_otsu_threshold`/`cdp_metrics` but rewrite them vectorised (3×3 code = convolution of bits with powers of two + `np.bincount`), add a sampling function, fix AUC/threshold selection, write a new loader for whatever data SIP provides. Estimated effort for a competent M1 student: **6-10 h** for the core (vectorised codebook + predict + masks + metrics + unit tests on synthetic data), **+3-5 h** for a new data loader and evaluation script (ROC, AUC, P_e with a validation split). The `.sh`, notebooks, `download_script.sh` and dataset classes: **rewrite/ignore** (internal paths).

### 2.2 `cdp-ml-fakes/` (Chaban et al., WIFS 2021: ML copy attack on 1x1 CDP)

**Content** [V]: `estimation/` = template estimator x → t̂ (U-Net generator + "ClassicalDiscriminator") in **TensorFlow/Keras**, by Olga Taran (header of `train_estimator.py`); `authentication/` = feature extraction + SVMs by Roman Chaban.
- `estimation/libs/UNet.py` (114 lines): Keras U-Net, encoder filters `filters[1..5]`, 5×5 first conv, dropout 0.5, transposed-conv decoder, sigmoid output.
- `estimation/libs/Discriminators.py`: 6 conv layers stride 2, BatchNorm, LeakyReLU 0.2, dense sigmoid.
- `estimation/libs/EstimatiorModel.py`: model `[U-Net(x), D(U-Net(x))]` compiled with losses `[mse, binary_crossentropy]`, weights `[1, 0.001]` (config) = "Dtt + Dt" terms (MSE between t̂ and t plus adversarial term).
- `estimation/train_estimator.py`: alternates `DtModel.train_on_batch` (real t vs t̂) and estimator step; optional Gaussian noise on inputs (`noise_std` 0.05) when `is_stochastic`.
- `estimation/test_estimator.py`: block-wise prediction (`image2blocks.py`), symbol-wise majority binarisation (`utils.postProcessingSimbolWise`, threshold 0.5), Hamming error per symbol, writes `%04d.png` estimates.
- `estimation/configuration.yml` [V]: batch 18, U-Net filters `[16, 64, 128, 128, 256, 256]`, lr 1e-4 Adam, MSE; discriminator filters `[128, 64, 32, 16, 8, 1]`, BCE, weight 0.001; dataset "Indigo 1x1 base", `templates_path: ./data/HP55/density_50/binary/`, `printed_path: ./data/HP55/density_50/original/` (lines 29-30), `bad_indices: [5]`, sub-blocks 256×256 step 256, full images 1520×1520, split 0.4/0.1/0.5. File naming `%04d.png` (`BaseDataLoader.py:32`).
- `authentication/metrics.py` (142 lines): for each synchronised scan, Otsu binarisation (`cv.threshold(..., THRESH_OTSU)`), split into 684×684 blocks, computes **Jaccard** (sklearn), **SSIM** (skimage), **normalised cross-correlation** (`cv.TM_CCORR_NORMED`), **Hamming** (XOR count / size); expects folders `HPI55_des3_812.8dpi_2400dpi/dens50/??????.tif*`, `HPI55_EHPI55_...`, `HPI55_EHPI76_...`, `HPI76_...` (lines 117-125) and templates path argument "/.../templates/sync/dens50" (line 21); writes `metrics.csv`.
- `authentication/svms.py` (160 lines): one-class SVM (`OneClassSVM(nu=0.01, gamma=0.3)`) trained on originals of one printer, two-class SVC (`gamma=0.3`, RBF) on originals + one fake type, StandardScaler, 20% training ratio, 20 seeds, metric subsets {all 4, (corr, jaccard), (hamming, ssim)}; outputs P_miss/P_fa per test subset into `svms.csv`. Label mapping `HPI{P}_EHPI{E}` → `f^{P/E}` (lines 31-38).
- Dependencies `env.yml` [V]: conda export for osx-arm64 mixing **tensorflow 2.4.1** and **pytorch 1.8.0**, numpy 1.20.1, opencv 4.5.1, scikit-learn 0.24.2, scikit-image 0.18.1, p-tqdm 1.3.3, pandas 1.2.4, plus unrelated packages (qrcode, pyzbar, rawpy, linear-attention-transformer).

**Bugs (static reading)**:
- `EstimatiorModel.py` uses `keras.callbacks.TensorBoard` (line 18) and `tf.keras.losses/optimizers` (68-76) but never imports `keras` or `tf` (only star imports from `tensorflow.keras.models/layers`) → NameError [V import list; I runtime].
- `EstimatiorModel.py:40` reads `config.models["unet"]["output_channels"]`, key absent from `configuration.yml` → KeyError [V].
- `DataLoader._loadImages(self, args, inds)` (line 80) overrides `BaseDataLoader._loadImages(self, list, args, inds)` but `_loadData` calls it with 3 positional args (BaseDataLoader 91-100) → TypeError; `normaliseDynamicRange(image, args)` called with 2 args (DataLoader 101-102) but defined with 1 (BaseClass 18) → TypeError; `args["train_indices"]` only exists if `seed >= 0` (BaseDataLoader 87-88) and `train_estimator.py` has no `--seed` → KeyError [V].
- `test_estimator.py:97` passes `target_symbol_size=` to `postProcessingSimbolWise`, which has no such parameter (`utils.py:49`); `"%04d.png" % file_names[l]` formats a string with `%d` (line 100) → TypeError [V].
- `metrics.py:128`: `dir / f'dens{args.dens}'` with `dir` a `str` → TypeError [V]; Jaccard and `cv.bitwise_xor` mix a [0,1] float template with a 0/255 uint8 binary (lines 89-101) [I: likely errors or wrong values].
- `svms.py`: test sets include the training samples (it tests on all rows of each subset, lines 114-118) → optimistic; comment on lines 122-123 has P_fa/P_miss swapped relative to the code [V].

**Verdict**: estimation = **rewrite** (in PyTorch, using it only as a spec: U-Net + small discriminator, MSE + 0.001·BCE): **8-12 h**, or reuse the PyTorch U-Net of `digital-twin/without-discriminators` (§2.9) in **3-5 h**. Authentication metrics/SVM = **adapt** (fix paths/dtypes/leakage): **2-4 h**.

### 2.3 `cdp_supervised_ad/` (Pulfer et al., ICIP 2022 "Authentication of CDP under ML attacks: a supervised approach")

**Content** [V]:
- `src/main.py` (320 lines): reads a JSON config (`configuration/configuration_reader.py`), splits indices 40/10/50 (`get_split`), trains "template net" + "verification net" (two ResNet-18 `EmbeddingNetwork`s, first conv replaced to accept 1 or 2 channels, `models/models.py`), early stopping on validation loss (patience), stores latent vectors (`lv/*.pt`) for test sets "(train)" and "(test)".
- In practice all shipped configs use `"CLASSIFICATION": true, "STACK": true` → the verification ResNet-18 receives the **2-channel stack [t, y]** and outputs **1 logit**; loss = BCE with sigmoid, originals = 1, fakes = 0 (`losses/losses.py`). The TLN (triplet loss) mode mentioned in README line 21 and in configs (`"LOSS": "tml"`) is **no longer implemented** (removed in history; `LOSS` is not a recognised key) [V]. With `CLASSIFICATION: false` the BCE would be applied to a 100-dim latent vector → shape error [I].
- `src/results_summary.py`: P_miss, P_fa at threshold 0.5 and AUC per (original, fake) pair; for multi-dim latents also L2 distance to template latent and one-class SVM on latents (threshold picked by `argmax(tpr − fpr)` on test data; OC-SVM fitted on the same originals it scores) [V].
- `src/simple.py` (246 lines): cleanest script: one original folder vs one fake folder, ResNet-18 + MLP + sigmoid, BCE, Adam, `--concat_ty` to stack t and y; index lists from text files (`train.txt`, `val.txt`, lines like `000123.tiff`); extra test on "synthetic printed" fakes.
- `src/data/cdp_dataset.py`: loads `t_dir`, list of `x_dirs`, list of `f_dirs`; keeps file names present in all folders whose integer stem is in the index list; `INDICES_BAD_A` (19 IDs) for the 5x5 dataset (line 15). `transforms.py`: flips, rotations {0,90,180,270}, gamma ∈ [0.4, 1.3].
- Configs [V]: `configurations/ICIP/*.json` use `/home/users/p/pulfer/indigo_supervised_ad/dataset/1x1/{templates, originals_55, originals_76, fakes_55_55, fakes_55_76, fakes_76_55, fakes_76_76}`; `mobile/a.json` uses `.../dataset/mobile/orig_template` and `orig_phone/HPI55_printdpi812.8_printrun1_session1_InvercoteG/iPhone12Pro_run1_ss100_focal12_apperture1` (+ run2 fakes as unseen test); `synthetic/train_55.json` trains on `dataset/scanner/fakes_synthetic` and tests on real fakes. Hyperparameters: batch 12-16, epochs 300-1000, patience 100-1000, lr 0.005-0.01, 5 runs, multi-GPU. All 12 JSON configs of this sub-project reference `/home/users/p/pulfer/...` (54 more in `cdp_unsupervised_ad/confs`, 66 in total) [V].
- Scripts: SLURM on partition `shared-gpu`, `module load GCC/10.2.0 CUDA/11.1.1 Python/3.8.6`, `pip install torch==1.10.0+cu113` (commented) (`scripts/sbatch_*.sh`) [V] (UNIGE HPC cluster [I]).
- Dependencies (`requirements.txt`) [V]: `numpy~=1.19.2`, `pandas~=1.3.4`, `seaborn~=0.11.2`, opencv-python, `matplotlib~=3.4.3`, `scikit-learn~=1.0.1`, `pillow~=8.4.0`, torch (unpinned), `torchvision~=0.8.2`, tensorboard, `setuptools==59.5.0`.

**Bugs** :
- `simple.py:170-172`: `best_val_loss` is never updated → the model is saved after **every** epoch with lower-than-inf loss, i.e. always; the "best" model is the last one [V].
- `simple.py:217`: extra test set `np.arange(721)` includes training indices; `main.py:290-316`: the "unseen" test re-uses `get_split(train_percent=0, val_percent=0)`, so test originals include training originals [V].
- `transforms.py`: `NormalizeAll` returns float32 in [0, 255] (lines 24-35, docstring says [0,1]); training post-transform applies `torchvision.transforms.functional.adjust_gamma` which clamps float tensors to [0, 1] [I: torchvision semantics] → training images are effectively binarised (0 stays 0, everything else 1) while val/test images stay in [0, 255]. Worth checking before reuse.
- README (lines 16-17) mentions folders `new/` and `/main/tensorboard_logs/` that the code does not use [V].

**Verdict**: **adapt** `simple.py` + `cdp_dataset.py` as a supervised baseline (fix saving, splits, normalisation, metrics): **3-5 h**. `main.py`/`results_summary.py`: reuse ideas only.

### 2.4 `cdp_unsupervised_ad/` (Pulfer et al., WIFS 2022 "Anomaly localization for CDP through print estimation")

**GitHub snapshot** (= GitLab commit `6322a6b`, pre-refactor) [V]:
- README title "CDP authentication based on synthetic physical templates". Modes `t2x`, `t2xa`, `x2t`, `x2ta`, `both`, `both_a` (README 29-37).
- `src/models/models.py`: small encoder/bottleneck/decoder CNN (7×7 conv, 2 stride-2 downsamplings, 1 residual block with InstanceNorm, 2 transposed convs, sigmoid), `hidden_channels=10`. Output 1 channel (estimate) or 2 (estimate + confidence map).
- `src/models/utils.py:forward`: `t2x` loss = MSE(x̂ = f(t), x) → a **deterministic learned print model (digital twin)** trained on originals only; `*a` modes add a confidence map regressed onto normalize(1 − |diff|); `both_a` adds cycle losses.
- `src/utils/anomaly_functions.py:get_anomaly_score`: for `t2x`, `c = keep_top_percent(1 − |x̂ − t|, 0.85)` (top 15 % most confident pixels), score = Σ c · (x̂ − y)² (lines 26-31) = one-class authentication; `x2t` = MSE after binarising t̂ at 0.5. Modes `both`/`both_a` reference `Mode.MODE_T2X` etc. (lines 42-48) but **`Mode` is defined nowhere** → NameError [V: grep].
- `src/main.py`: train with Adam, keep best val loss, test → `o_scores.npy`, `f_scores.npy`, `AUC_scores.txt` (AUC with fakes as positive class, `utils/utils.py:91-95`), histogram PNG, `auc_scores.json`.
- `src/data/utils.py:9`: `BAD_IDX_MOBILE` list (137 entries, 131 unique, i.e. with duplicates) for the mobile data. `data/transforms.py`: `ResizeAll` default 228×228 (line 63). Images read with `cv2.IMREAD_GRAYSCALE` (8-bit) (`cdp_dataset.py:189`).
- `src/data/store_synthetic.py`: loads `t2x.pt` models for printers 55/76 and seeds 0-9 and writes **synthetic printed CDPs** for all templates (`PROJECT_DIR = "/Users/bp/Desktop/Projects/cdp_unsupervised_ad"`, line 10).
- `src/get_results.py`: paper tables/plots: MSE, SSIM, Pearson (`TM_CCOEFF`), normalised Pearson (`TM_CCOEFF_NORMED`) between reference (template, an original of another run, or a synthetic) and probe, for iPhone12Pro/SamsungGN20U runs 1-6 (`rcod_hist`), scanner originals 55/76 and fakes 55_55..76_76, synthetic codes; P_e = (6·P_fa + P_miss)/7 (line 289). Hard-coded `PROJECT_DIR = "/Users/bp/Desktop/Projects/cdp_unsupervised_ad/"` (line 17).
- `src/scores.json` (25.5 MB) [V]: 11,712 keys = precomputed ROC curves (fpr/tpr/threshold) for 'template' (960 keys), 'Original/Synthetic iPhone/Samsung (run)' (2,592 each) and scanner (192 each) references. Mobile curves have FPR steps of 1/690 → **690 CDPs common to all folders** [I from step size; `get_results.py:82-96` intersects file names]. This is the only results artefact in the repo.
- Configs: `confs/wifs/wifs_55.json` (t2x, 300 epochs, lr 0.01, bs 32, tp 0.6, vp 0.1, `/home/users/p/pulfer/cdp_unsupervised_ad/datasets/1x1/{templates,originals_55,fakes_55_55,fakes_76_55}`), `confs/mobile/{iPhone,Samsung}{1..6}.json` (train on one phone/run, test on fakes of all 12 phone/run folders, `rcod_hist`), `confs/efficiency/*` (tp = vp = 0.001..0.020, i.e. ~1-29 training codes). Scripts reference `confs/cross` and `confs/transfer`, **which are not in the repo** [V].
- Dependencies: `requirements.txt` = numpy, **`sklearn`** (deprecated pip name), matplotlib, opencv-python, torch, torchvision, all unpinned [V].

**GitLab HEAD `ebc011f` (2023-10-13, "Major refactor", history squashed to 1 commit)** [V]: only `src/{main.py, data.py, model.py, make_confs.py}` (480 lines), PyTorch Lightning + Weights & Biases, black/isort pre-commit, no README.
- `model.py`: `ShallowUNet` (3 levels, InstanceNorm, sigmoid) as `PrinterModel` (t → x̂), loss = masked MSE against **all N acquisitions** of the same template; test score = MSE(x̂, y), ROC AUC logged.
- `data.py`: **new layout** `<template_dir>/rcod/<id>.tiff`, `<orig_dir>/rcod/<id>/<several images>`, `<fake_dir>/rcod/<id>/<several images>` (lines 57-68, 131-133), template upscaled with nearest neighbour to the photo size (81-87). This matches the WIFS-2024 dataset structure (§3) [I].
- `make_confs.py` lines 19-29: `orig_template`, `orig_phone_tifs/HPI55_printdpi812.8_printrun1_session2_InvercoteG`, `fake_phone_tifs/HPI55_printdpi812.8_printrun1_session2_InvercoteG_EHPI76`; `.vscode/launch.json` uses `configs/BP_iPhone14Pro_BP_tele_m3_s6_bsm_none.yaml` (iPhone 14 Pro, newer acquisitions) [V].
- Bug: `test_step` (model.py 125-132) overwrites `mses_origs`/`mses_fakes` inside the loops, so only the **last sample of each batch** is scored [V].
- Requirements: numpy, opencv-python, pre-commit, pytorch_lightning, scikit-learn, torch, torchvision, tqdm, wandb (unpinned) [V]. No license.

**Verdict**: **adapt**. The GitLab refactor is the better base for a one-class "digital twin" baseline on the new layout (fix `test_step`, drop W&B or make optional): **3-5 h**. The old snapshot is useful for `t2x` + confidence-weighted score and `get_results.py` metric definitions: **4-6 h** to port. `scores.json` can be used to re-plot the paper's ROC curves without data (**1-2 h**).

### 2.5 `mobile-authentication-of-CDP/` (Taran et al., WIFS 2021 "Mobile authentication of CDP: how critical is to know fakes?")

**Content** [V]: Keras/TensorFlow code by Olga Taran.
- `supervised_classification/train.py`, `test.py`, `tsne_latent_space.py` + `libs/Classifier.py` (3 conv layers (32,16,8 filters, 5×5), optional 3×3 max-pool, dense 512-128-64-16, softmax over 2 or 5 classes), `ClassificationModel.py`, `ClassifierDataLoader.py`. Classes: original + 4 fakes. Default data paths (`train.py` 24-29): `../data/original/rgb/`, `../data/fakes_1/paper_white/rgb/`, `../data/fakes_1/paper_gray/rgb/`, `../data/fakes_2/paper_white/rgb/`, `../data/fakes_2/paper_gray/rgb/`; templates `../data/binary/`.
- `one_class_classification/`: `train_Dtt_Dxx.py` / `train_Dtt_Dt_Dxx_Dx.py`: two U-Nets x → t̂ ("UnetT") and t̂ → x̂ ("UnetX") with discriminators Dt and Dx (losses "Dtt" = MSE(t̂, t), "Dxx" = MSE(x̂, x), adversarial "Dt", "Dx"; `configuration.yml` weights: UnetXUnetT loss_weight 25, discriminator 0.001); `test_*.py` compute metrics `["pearson", "xor_otsu", "mse", "l1"]`; `oc-svm_*.py`: **OC-SVM** (`nu=0.0005`, `gamma=0.1`, RBF, StandardScaler) on 2-D features (d_Hamming(t, t̂), d_l2(x, x̂)) trained on originals only (lines 53-58, 95-96).
- `configuration.yml`: symbol size **5**, images **330×330×3** (RGB), `bad_indices` 19 IDs (29 ... 300), batch 128, augmentations rotation {0,90,180,270} and gamma 0.5-1.2, split 0.4/0.1/0.5. Supervised config `dataset_name: PGC_5x5`.
- Dependencies (`requirements.txt`, 57 pins) [V]: `tensorflow==2.0.0`, `Keras==2.3.1`, `torch==1.7.0`, `torchvision==0.8.1`, `numpy==1.18.1`, `scikit-learn==0.23.0`, `scikit-image==0.17.2`, `h5py==2.10.0`, ...

**Bugs** [V]: `ClassificationModel.py:7` imports `libs.to_public.BaseClass` (folder does not exist); `__initClassificationModel(args)` is called with an argument (line 33) but defined without (line 38); `train_Dtt_Dxx.py:14-15` imports `libs._yaml_utils` and `libs._utils` (files are `yaml_utils.py`, `utils.py`). Data folder on GitLab contains only an empty README.

**Verdict**: **rewrite** (ideas only: 2-feature OC-SVM, x→t̂→x̂ cycle). Re-implementing the one-class pipeline in PyTorch: **10-15 h**. Low priority unless SIP provides the 5x5 Indigo Mobile data.

### 2.6 `clonability-of-printable-graphical-codes/` (Taran, Bonev, Voloshynovskiy, ICASSP 2019)

PyTorch (old `torch.autograd.Variable`), fully connected / batch-norm nets estimating binary codes from printed blocks (`libs/FC_model.py`, `libs/BN_model.py`), threshold selection on validation (`test_thr.py`), regeneration (`codes_regeneration.py`), Hamming errors (`binary_codes_errors.py`) [V]. All scripts import `github.libs.*` (e.g. `train_model.py:9-11`), a package path that does not exist in the repo → ImportError [V]. Uses `scipy.misc` (removed in modern SciPy) [V]. Dataset link `https://cuicloud.unige.ch/index.php/s/t65MFSNrS4dmMTQ` (readme line 46) is dead (§3). No license. **Verdict: ignore** (historical; superseded by cdp-ml-fakes). Rewrite if ever needed: 3-5 h.

### 2.7 `datasets/`

Byte-identical copy of `snf-it-dis/datasets` (`diff -rq` empty) [V]. See §3.

### 2.8 Non-CDP sub-projects (no role in the CDP project)

| Folder | Paper | Framework | Notes |
|---|---|---|---|
| `Bottlenecks-CLUB/` | TIFS 2023 (privacy funnel / info bottleneck), notebooks on Colored-MNIST, CelebA | TF 2.11, chainer 7.8.1 | only MIT-licensed folder |
| `IB-semi-supervised-classification/` | Entropy 2020, VIB semi-supervised on MNIST | TF 2.0 / Keras 2.3.1 | includes `Supplementary material.pdf` |
| `multi-channel-KDA/` | EURASIP JIS 2020, key-based diversified aggregation vs C&W, one-pixel, PGD attacks | PyTorch + TF | Carlini code (BSD-2) references a LICENCE file that is absent |
| `defending-adversarial-attacks-by-RD/` | CVPR 2019 randomized diversification | Keras/TF | same Carlini helper files |

Verdict: not relevant (0 h).

### 2.9 GitLab-only: `digital-twin/` (Belousov et al., WIFS 2022 "Digital twins of physical printing-imaging channel")

**Content** [V]: README (41 lines; line 40 "## License", line 41 "TBD"), `2022_WIFS_slides.pdf` (6.7 MB), `scheme.png`, root `requirements.txt` **empty (0 bytes)**; two sub-folders:
- `with-discriminators/`: a fork of **CUT** (Taesung Park, contrastive-unpaired-translation) with CycleGAN/pix2pix, BSD-style `LICENSE` (CUT + CycleGAN copyrights) [V]. SIP additions: `models/turbo_model.py` ("TURBO": two generators G_A: template→printed, G_B: printed→template, four discriminators D_est_A/B and D_rec_A/B, L1 cycle and identity losses, optional paired L1 "estimation" loss `lambda_estimation` for aligned data, GAN hacks `p_flip`, `p_noise`, `w_noise`, `G_threshold`, `D_threshold`), W&B logging, `evaluate.py` (FID via clean-fid, MSE, SSIM, Hamming error = **minimum over all skimage thresholding methods**, an oracle choice, `evaluate.py` lines 168-179), `launch_command` with the exact training commands, e.g. `python train.py --dataroot ./../data/i2i/1x1/HPI76/template2printed/ --input_nc 1 --output_nc 1 --model cycle_gan --n_epochs 200 --n_epochs_decay 200 --no_flip --preprocess none --load_size 256 --batch_size 8` (line 11). Expected data: CUT/pix2pix layout `trainA/ trainB/ valA/ valB/` (A = templates, B = printed). `evaluate.py` hard-codes `N_IMAGES = 144 * 4` (line 39), `SEED = 228` (line 40), `DATAROOT = f'./../data/i2i/{BLOCK_SIZE}/HPI76/'` (line 43) and a constant `template_printed_fid = 303.9226520919982` (line 135, the FID computation is commented out on line 134). Env: `environment.yml` pins python 3.6 / pytorch 1.4.0; `requirements.txt` torch>=1.4.0, torchvision>=0.5.0, dominate, visdom, GPUtil, wandb.
- `without-discriminators/` (Hydra): `model.py` (ResNet-style encoder/decoder, U-Net with bilinear upsampling, EfficientUNet via `efficientunet-pytorch`), `train.py` (AdamW, `MSELoss`/`BCELoss`, 120 epochs, batch 8, W&B, saves every epoch), `test.py`, `data_utils.py` (paired PNG folders). Directions `printed2template` (= attack/estimation) and `template2printed` (= digital twin). Configs: `conf/data/scanner.yaml` (`./../data/i2i/1x1/HPI76/template2printed/` with trainA/trainB/valA/valB) and `conf/data/mobile.yaml` (`./../data/2022/original`, `printed/HPI55/InvercoteG/printrun1/${device}/run${scanrun}-${normalization}`, `train.txt`/`val.txt`, devices iPhone12Pro/SamsungGN20U, hist/orig normalisation, comment "'mobile' for TIFS-2023"). Requirements pinned with `>=` (torch>=1.13.0, hydra-core>=1.3.2, clean-fid, efficientunet-pytorch, wandb).
- **Bugs** [V]: `test.py:16` imports `evaluation` (no such file; the functions live in `with-discriminators/evaluate.py`); `test.py:38` forces `i = 116` and `break`s after the first epoch (debug leftovers); `data_utils.create_dataloaders` only understands the scanner keys (`template_dir_train`, ...) although the default data config is `mobile` (`conf/config.yaml:24`) → the mobile path is incomplete.
- **Verdict**: `without-discriminators`: **adapt** (cleanest PyTorch U-Net/ResNet for template↔printed regression; write a loader, add `evaluation.py`): **4-8 h**. `with-discriminators` (TURBO/CycleGAN): **reuse as-is via CLI** if a GAN-based twin is needed, but expect environment friction (old CUT code base, visdom/dominate): **6-10 h** including data preparation.

`stochastic-digital-twin` (GitLab id 8960): empty repository, no commits [V]. Nothing to reuse.

---

## 3. Public datasets (snf-it-dis) and link tests

DNS status on 2026-11-08 [V]: `host sip.unige.ch`, `host sipcloud.unige.ch`, `host cuicloud.unige.ch` → **NXDOMAIN**; `p3.snf.ch` → NXDOMAIN. Control hosts resolve and respond (`www.unige.ch` 200, `arxiv.org` 200, `gitlab.unige.ch` 302). So **every dataset download link and every sip.unige.ch page/image in these READMEs is dead from the public internet**; the README images (`http://sip.unige.ch/files/...`) do not render either.

| URL (exact) | Where | `curl -sI -m 20` result |
|---|---|---|
| https://sipcloud.unige.ch/index.php/s/TBzWKaCS77tcYPa | Indigo 1x1 base download (`indigo1x1base/README.md:2`) | curl exit 6 "Could not resolve host", HTTP 000 |
| https://sipcloud.unige.ch/index.php/s/94FFq8nKjMwtWG7 | Indigo Mobile download (`indigomobile/README.md:2`) | exit 6, HTTP 000 |
| https://cuicloud.unige.ch/index.php/s/t65MFSNrS4dmMTQ | ICASSP 2019 PGC dataset (`clonability.../readme.md:46`) | exit 6, HTTP 000 |
| https://sipcloud.unige.ch/index.php/s/LXocbF8LaBPJyrY | WIFS 2024 dataset (romaroman/cdp-synthetics-dataset README line 1) | exit 6, HTTP 000 |
| http://sip.unige.ch/projects/snf-it-dis/datasets/indigo-base/ | "Data and comprehensive description" (`cdp-ml-fakes/README.md:12`) | exit 6, HTTP 000 |
| http://sip.unige.ch/projects/snf-it-dis/datasets/indigo-mobile | (`mobile.../README.md:16`) | NXDOMAIN (same host) |
| https://p3.snf.ch/Project-182063 | SNF project page | exit 6, HTTP 000 (data.snf.ch resolves; not checked further) |
| https://github.com/romaroman/cdp-synthetics-dataset | dataset README | HTTP 200 (README only, no data) |

### 3.1 Indigo 1x1 base (`snf-it-dis/datasets/indigo1x1base/README.md`)

- What: "Public dataset of copy detection patterns (CDP) based on DataMatrix modulation" (line 2) [V].
- Symbol size: "Symbol size: **1x1**" (line 8). Printers: "HP Indigo 5500 (HPI 55), prints at **812.8**dpi" and "HP Indigo 7600 (HPI 76), prints at **812.8**dpi" (lines 10-11). Acquisition: "Epson Perfection V850 Pro", "at 2400/6400dpi, 16bit grayscale", "unsharp mask: **High**, brightness: **+35**" (lines 13-15) [V].
- Amounts (from `data_amount.png`, text in the figure) [V]: "3600 templates" = "720 templates x 5 densities"; "7200 printed originals" = "720 templates x 5 densities x printed on 2 printers (HPI 55 & 76)", "Scanned with Epson V850 at 6400dpi"; "7200 estimated templates" = "720 estimated templates x estimated from 2 printers (HPI 55 & 76) x 5 densities"; "2880 printed fakes" = "720 estimated templates x estimated from 2 printers x 1 density (50%) x printed on 2 printers", "Scanned with Epson V850 at 2400dpi". Densities shown: 30 %, 35 %, 40 %, 45 %, 50 % (lines 95-103; note the 40 % cell displays the 35 % image, line 111).
- Fakes: ML-based (estimated templates reprinted): "Fake 55 / 55", "Fake 55 / 76", "Fake 76 / 55", "Fake 76 / 76" (lines 50-72). The paper text: "fake f mm/nn is obtained from xnn by the process of deepnet-based binarization, printed using HPImm and rescanned" (arXiv 2212.07326, §IV-A) [V]. Paper: templates 228×228 symbols, scans 684×684 (k = 3) [V].
- Paper/substrate: not stated in this README; code folder names say `InvercoteG` [V for code].
- Size in GB: **not stated** anywhere; link dead, so unknown [V].
- License/usage: "Indigo 1x1 base data set is not for any commercial usage, distribution or reproduction. It is solely for academic usage. The authors do no make any warranty..." (line 5) [V].
- Paper: Chaban et al., "Machine learning attack on copy detection patterns: are 1x1 patterns cloneable?", WIFS 2021, Montpellier (lines 123-130) [V].

### 3.2 Indigo Mobile (`indigomobile/README.md`)

- What: "Public dataset of copy detection patterns (CDP) based on DataMatrix modulation" (line 2) [V].
- Printer: "HP Indigo 5500 DS", "resolution 812 dpi" (lines 9-10). Phone: "iPhone XS", "automatic photo shooting settings", "under the regular light conditions" (lines 12-14) [V].
- Fakes (hand-crafted copies, not ML): "Fakes #1 white: RICOH MP C307 on the white paper", "Fakes #1 gray: RICOH MP C307 on the gray paper", "Fakes #2 white: Samsung CLX-6220FX on the white paper", "Fakes #2 gray: Samsung CLX-6220FX on the gray paper" (lines 16-19) [V].
- Symbol size / number of codes: not in the README. Code says symbol size 5 and 330×330×3 RGB images (`mobile.../one_class_classification/configuration.yml` lines 36-41), dataset name `PGC_5x5`, bad indices up to 300 [V for config; I that ≈300+ codes].
- Size in GB: not stated. License: same academic-only clause (line 5). Paper: Taran et al., WIFS 2021 (lines 84-94) [V].

### 3.3 Indigo 1x1 variability (`indigo1x1variability/README.md`)

- Only a title, the usage clause **copy-pasted from Indigo 1x1 base** ("Indigo 1x1 base data set is not for any commercial usage...", line 5) and a citation: Chaban et al., "Printing variability of copy detection patterns", WIFS 2022, Shanghai (lines 9-16) [V]. **No download link, no description, no amounts** (draft README added in commit `0810ea8`, 2022-12-05, "add WIFS 2022 variability draft readme") [V].

### 3.4 WIFS 2024 synthetic dataset (outside sip-group, but the most recent public description)

From `romaroman/cdp-synthetics-dataset/README.md` (fetched via GitHub API) [V]: "contains only postprocessed versions of images, aligned with respect to the digital template and cropped. The original images may be available upon request." Structure: `orig_scan/`, `fake_scan/`, `orig_phone/`, `fake_phone/`, `orig_templates/`; 1st level `HPI55_printrun1_session2_InvercoteG`, fakes `..._EHPI76` ("5th term is the name of the printer used for estimation of digital template before printing them"); 2nd level acquisition e.g. `iPhone12Pro_LAB_run1_scale3_wide_2x_RC_office`, `iPhoneXS_LAB_run1_scale3_wide_2x_RC_office`, `EpsonV850_run1_scandpi2400_scale3` (`scale3` = 3×3 pixels per template symbol; `wide`/`uwide` camera; `x` = digital zoom); 3rd level `rcod`; 4th level "subdirectories, each named after CDP unique identifier. Each subdirectory contains images of the same CDP acquired N times." Paper: R. Chaban et al., "Assessing the Viability of Synthetic Physical Copy Detection Patterns on Different Imaging Systems", WIFS 2024, Rome. Download link dead (table above). The ICIP 2026 repo expects `wifs2024dataset/wifs2024dataset/orig_template/rcod/000001.tiff` and mentions 7 imaging devices [V].

### 3.5 Non-public datasets referenced by the code (not downloadable)

| Name / path | Referenced in | Content (from paths) |
|---|---|---|
| `gallager.unige.ch:/ndata/chaban/cdp/images/d1_ps1_dens0.5_rep1` | pattern-reliability README 59, download_script.sh 71-72 | templates, scanner (2400 dpi) and phone (iPhone12Pro, SamsungGN20U, runs 1-6) originals HPI55 session1 + fakes EHPI55, U-Net estimates |
| `/media/tuttj/phd_data/datasets/2023_Indigo_1x1_mobile` | Dataset_cdp.py:8 | same phone data, `rcod` and `rcod_hist`, `removed.csv` |
| `/media/tuttj/phd_data/datasets/pattern_reliability_tifs_2023[_hist_matched]` | find_missing_samples.py:4, notebooks | `scanner/run_{0,1}/{original,fake}`, `removed_{scanner,iphone,samsung}.csv` |
| `/home/users/p/pulfer/{indigo_supervised_ad,cdp_supervised_ad,cdp_unsupervised_ad}/dataset(s)/...` | 66 JSON configs, sbatch scripts | 1x1 scanner (`originals_55/76`, `fakes_55_55..76_76`, `fakes_synthetic`), mobile (`orig_template`, `orig_phone/...`) |
| `/Users/bp/Desktop/Projects/cdp_unsupervised_ad/datasets/...` | get_results.py:17, store_synthetic.py:10 | adds `synthetic_phone/.../seed_0`, `scanner/synthetic_{55,76}/seed_0` |
| `./../data/i2i/1x1/HPI76/template2printed/{trainA,trainB,valA,valB}` | digital-twin | paired template/printed PNGs |
| `orig_phone_tifs/HPI55_..._session2_InvercoteG`, `fake_phone_tifs/..._EHPI76`, iPhone14Pro configs | GitLab cdp_unsupervised_ad make_confs.py, launch.json | newer session-2 phone data |

The phone data used by pattern-reliability (iPhone 12 Pro + Samsung Galaxy Note 20 Ultra [I from "SamsungGN20U"], 6 acquisition runs, 1440 codes) is **not among the public datasets**.

---

## 4. Summary table

| Component | Role | Verdict | Effort (h) | Notes |
|---|---|---|---|---|
| pattern-reliability `lib/predictor_functions.py` | BPC codebook P_b(ω), P(ω) on 3×3 neighbourhoods, Otsu(+majority) estimator, prediction map | adapt (vectorise, add sampling) | 4-6 | faithful to arXiv 2212.07326 Alg. 1; slow loops; batch-of-1 squeeze bug |
| pattern-reliability `lib/cdp_metrics.py` | masked MSE/L1/Hamming/Pearson/LLS | adapt | 1-2 | SSIM advertised but missing; Pool per call |
| pattern-reliability `measure_metrics.py` | μ sweep, ROC, AUC | adapt | 2-3 | AUC unflipped for distances; μ/γ chosen on test; mask `<=` |
| pattern-reliability datasets + scripts + notebooks | loaders, sweeps, plots | rewrite / reference only | 2-4 (new loader) | hard-coded `/media/tuttj`, gallager; notebooks out of sync with lib; `shutdown -h now` |
| cdp-ml-fakes estimation | ML attack (U-Net x→t̂ + discriminator) | rewrite (PyTorch) | 8-12 (3-5 if reusing digital-twin U-Net) | TF/Keras, several runtime errors by inspection |
| cdp-ml-fakes authentication | Jaccard/SSIM/corr/Hamming + OC-SVM/SVC | adapt | 2-4 | str/Path bug, dtype mix, train-test leakage |
| cdp_supervised_ad `simple.py` (+ dataset) | supervised ResNet-18 on [t, y] | adapt | 3-5 | best-model bug, leakage, gamma clamp issue [I] |
| cdp_supervised_ad `main.py`, `results_summary.py` | multi-fake training, OC-SVM on latents | reference only | 1-2 to read | TLN mode removed; 66 configs with `/home/users/p/pulfer` |
| cdp_unsupervised_ad (GitHub, old) | t2x digital twin + confidence-weighted anomaly score; synthetic printed codes | adapt | 4-6 | `Mode` undefined for both/both_a; missing confs/cross, confs/transfer |
| cdp_unsupervised_ad `scores.json` | precomputed ROC curves (template/original/synthetic refs) | reuse as-is | 1-2 | only shipped results artefact |
| cdp_unsupervised_ad (GitLab refactor) | Lightning t→x̂ printer model, multi-acquisition layout | adapt | 3-5 | test_step keeps last sample only; W&B required |
| digital-twin `without-discriminators` | U-Net/ResNet/EfficientUNet template↔printed regression | adapt | 4-8 | missing `evaluation.py`; mobile loader missing |
| digital-twin `with-discriminators` | TURBO/CycleGAN/CUT GAN twin | reuse via CLI | 6-10 | BSD-licensed CUT fork; old env; oracle Hamming metric |
| mobile-authentication-of-CDP | iPhone XS 5x5: supervised CNN, OC-SVM on (d_H(t,t̂), d_l2(x,x̂)) | rewrite (ideas only) | 10-15 | TF 2.0; missing modules `libs/to_public`, `libs/_utils` |
| clonability-of-printable-graphical-codes | 2019 FC/BN clone attack | ignore | 0 (3-5 to rewrite) | broken `github.libs` imports, dead data link |
| Bottlenecks-CLUB, IB, multi-channel-KDA, defending-RD | non-CDP | ignore | 0 | |
| stochastic-digital-twin (GitLab) | (empty) | n/a | 0 | no commits |
| snf-it-dis dataset READMEs | dataset documentation | reference | 0 | all download links dead (NXDOMAIN) |

---

## 5. Code by capability

**(a) Generative / simulation model of the print-scan channel**
- BPC codebook: `pattern-reliability/lib/predictor_functions.py` (`train_codebook` 12-88 learns P(ω) = P(T̃=1|ω) and P_b(ω); `predict` 304-345 maps a template to per-symbol probabilities). This is a full **probabilistic model of the binarised channel output t̃ given t** (Markov, stationary, conditionally independent, paper eqs. 1-7), but **no function samples from it** (sampling t̃ ~ Bernoulli(P(ω_ij)) is a one-liner to add) and it does **not generate grayscale prints x**. Completeness: model estimation complete; generation 0 % [V].
- Learned deterministic print models (t → x̂): `cdp_unsupervised_ad/src/models/models.py` (mode `t2x`) + `src/data/store_synthetic.py` (writes synthetic printed codes for 10 seeds × 2 printers) [V]; GitLab refactor `src/model.py` `PrinterModel` [V]; `digital-twin` (both folders, direction `template2printed`) [V]. These are regression/GAN twins without explicit noise model (the "stochastic-digital-twin" repo is empty).
- Outside sip-group: `romaroman/cdp-synthetics` (pix2pix synthetic physical CDP, WIFS 2024) and `IvanOleksiyuk/cdp-dual-synthetics` (ICIP 2026) [V metadata only].

**(b) ML-based attacks / fake generation (template estimation x → t̂)**
- `cdp-ml-fakes/estimation/` (Keras U-Net + discriminator; the method that produced the EHPI55/EHPI76 fakes of Indigo 1x1 base) - complete in intent, not runnable as committed [V].
- `digital-twin` direction `printed2template` (PyTorch U-Net/ResNet/EfficientUNet; CycleGAN/CUT/TURBO) - mostly complete for the scanner data [V].
- `mobile-authentication-of-CDP/libs/EstimatiorModel.py` (UnetT x → t̂) [V].
- `clonability-of-printable-graphical-codes/` (FC/BN nets, 2019) [V].
- `download_script.sh` mentions `unet_estimation` folders on the server (U-Net estimates of phone images) - data, not code [V].

**(c) Authentication classifiers**
- One-class / blind: pattern-reliability (codebook LLS and masked metrics, trained on originals only) [V, complete for phone data]; `cdp-ml-fakes/authentication/svms.py` OC-SVM on 4 metrics [V]; `cdp_unsupervised_ad` (t2x anomaly score) [V]; `mobile.../oc-svm_*.py` OC-SVM on 2 features [V]; `cdp_supervised_ad/src/results_summary.py` OC-SVM on ResNet latents [V].
- Supervised: `cdp_supervised_ad` (ResNet-18 BCE on stacked [t, y]) [V]; `cdp-ml-fakes/authentication/svms.py` two-class SVC [V]; `mobile.../supervised_classification` (5-class / 2-class CNN) [V].

**(d) Mobile phone authentication**
- pattern-reliability: iPhone12Pro and SamsungGN20U, runs 1-6, histogram-matched `rcod_hist`, cross-phone train/test via `-t`/`-d` [V].
- cdp_unsupervised_ad `confs/mobile/*` + `get_results.py` (same phones, synthetic references) [V]; GitLab refactor (iPhone 14 Pro configs) [V].
- cdp_supervised_ad `configurations/mobile/{a,b,c}.json` [V].
- mobile-authentication-of-CDP (iPhone XS, 5x5 codes, hand-crafted fakes) [V].

**(e) Digital twin models**
- GitLab `digital-twin` (official WIFS 2022 code; TURBO in `with-discriminators/models/turbo_model.py`) [V]; `cdp_unsupervised_ad` t2x [V]; GitLab `stochastic-digital-twin` empty [V].

---

## 6. Surprising or important findings

1. **All dataset download links are dead.** `sip.unige.ch`, `sipcloud.unige.ch` and `cuicloud.unige.ch` do not resolve (NXDOMAIN) on 2026-11-08, including the WIFS 2024 link. No copy on Zenodo. Data must come directly from SIP. [V]
2. **The data that pattern-reliability actually uses is not public**: iPhone12Pro/SamsungGN20U × 6 runs × 1440 codes on Tutt's disk / gallager server. The public "Indigo 1x1 base" is scanner-only (and Indigo Mobile is a different, 5x5 iPhone XS dataset). [V]
3. **No license on any CDP code** (pattern-reliability, cdp-ml-fakes, cdp_supervised_ad, cdp_unsupervised_ad, mobile, clonability; digital-twin README says "License TBD"; only the forked CUT part is BSD). pattern-reliability is labelled **"Predictor patent project"** (README line 1, download_script.sh line 8): check IP/patent status with the lab before publishing derived code (e.g. a public GitHub repo for the course). [V]
4. `digital-twin` is linked in the GitHub README but **missing from the GitHub snapshot**; it exists only on GitLab. pattern-reliability is **only** on GitHub (empty GitLab link). The GitLab `cdp_unsupervised_ad` was rewritten after the GitHub snapshot (history squashed into one commit, new multi-acquisition layout). [V]
5. **Notebooks and lib are out of sync** in pattern-reliability (`poolsize` vs `nb_cores`, 2 vs 1 outputs of `pool_predict`, class renamed). The committed notebooks show results produced by code that is not in the repo. The WIFS 2022 scanner pipeline (k = 3, majority vote) is not runnable from the committed loaders. [V]
6. **Paper vs code**: LLS in code is the negative mean of paper eq. (7) using P(ω) written as (1−P_b)t + P_b(1−t) (equivalent) [V+I]; mask is `P_b <= μ` in the script vs `P_b < μ` in the paper, and the notebook additionally drops `P_b <= 1e-5` [V]; paper fixes the decision threshold on a 100-sample validation set, code picks μ and γ on the test set [V]; paper allows border-ignoring or white padding, code ignores borders in training and pads with 1 in prediction (image convention 1 = white) [V; colour convention I]. Note the paper defines T_ij ~ Bern(p) with p = probability of **black**, while the code treats image value 1 (white) as the "1" symbol; P(ω) in code is P(t̃ = white). [V+I]
7. **Evaluation pitfalls across repos**: AUC not flipped for distance metrics (pattern-reliability); thresholds chosen on test data (pattern-reliability, cdp_supervised_ad results_summary); training samples included in test sets (cdp-ml-fakes svms.py, cdp_supervised_ad main/simple); oracle threshold choice for Hamming (digital-twin evaluate.py); last-sample-only scoring (GitLab cdp_unsupervised_ad); "best" model not tracked (simple.py). [V]
8. **Missing files referenced by code/docs**: `predictor_algorithm.png`, `visualize_codebooks.ipynb`, `visualize_metrics.ipynb` (pattern-reliability); `evaluation.py` (digital-twin/without-discriminators); `libs/to_public/BaseClass.py`, `libs/_utils.py`, `libs/_yaml_utils.py` (mobile); `confs/cross`, `confs/transfer` (cdp_unsupervised_ad scripts); `github.libs` package (clonability); `Mode` enum (cdp_unsupervised_ad anomaly_functions); root `requirements.txt` of digital-twin is empty; README of cdp-synthetics refers to a missing `requirements.txt`. [V]
9. `pattern-reliability/measure_metrics.sh:17` runs `shutdown -h now` after the sweep. [V]
10. **No Git LFS, no submodules** in the current trees; the first GitHub commit stored submodule gitlinks that were then flattened. No trained weights or codebooks are shipped anywhere; the only results artefact is `cdp_unsupervised_ad/src/scores.json` (25.5 MB of ROC curves). [V]
11. Framework zoo with old pins: TF 2.0/2.4 + Keras 2.3 (mobile, cdp-ml-fakes), PyTorch 1.4-1.12 (others), Lightning + W&B (refactor), Hydra (digital-twin). Expect to re-pin everything; nothing has tests. [V]
12. Dataset README glitches: the variability README is a draft with the base dataset's usage text and no link; in the base README the 40 % density column shows the 35 % image (line 111). [V]
13. Inconsistent folder names for the same data: `orig_templates` vs `orig_template`, `session0` vs `session1`, flat `rcod/<id>.tiff` (2021-2023 code) vs per-code sub-folders `rcod/<id>/<N images>` (WIFS 2024 dataset, GitLab refactor). A new loader will be needed whatever SIP provides. [V]
14. Recent SIP work exists outside the org: ICIP 2026 "Cross-Camera Dual-Synthetic Referencing" (MIT-licensed, tested Snakemake pipeline, 7 devices) and WIFS 2024 synthetic-CDP code/dataset. These are probably closer to the lab's current tooling than the 2021-2023 code audited here. [V metadata; not audited]

---

## 7. Practical take-aways for a 6-week CS-433 project (short)

- Ask SIP early for: (i) the current dataset (most likely the WIFS 2024 / session-2 layout) with an internal link, (ii) permission/licence for the code and the patent status of the "predictor", (iii) whether Tutt's thesis code is newer than `pattern-reliability/`.
- Re-implement the BPC codebook from `predictor_functions.py` in vectorised NumPy (≈ half a day), validate it on synthetic data, then add sampling t̃ ~ Bern(P(ω)) to get a generative baseline; use `cdp_metrics.py` definitions for masked metrics and a proper train/val/test split.
- For ML baselines, start from `cdp_supervised_ad/src/simple.py` (supervised) and the GitLab `cdp_unsupervised_ad` `PrinterModel` or `digital-twin/without-discriminators` U-Net (one-class digital twin), fixing the bugs listed above.

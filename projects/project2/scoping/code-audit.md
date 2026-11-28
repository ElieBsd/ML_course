# Audit du code SIP et inventaire des données (2026-11-08)

Audit en lecture seule : aucun code téléchargé n'a été exécuté. Les notebooks ont été lus en parsant leur JSON.
Un sous-agent a fait l'audit détaillé, en anglais, conservé tel quel dans `code-audit-detail.md` (pages, numéros de ligne).
J'ai revérifié moi-même les points marqués ✔ ; le reste est [V] (vérifié par le sous-agent en lisant fichier et ligne) ou [I] (déduit sans exécution).

## 1. Ce qui existe

| Dépôt | Contenu CDP | Dernier commit | Licence |
|---|---|---|---|
| github.com/sip-group/**snf-it-dis-code** | Instantané agrégé (5 commits, R. Chaban) de 6 sous-projets CDP + 4 hors sujet | 2023-06-23 ✔ | **Aucune** sur les dossiers CDP ✔ (seul `Bottlenecks-CLUB` est MIT, hors CDP) |
| github.com/sip-group/**snf-it-dis** | README + 3 READMEs de datasets, pas de code | 2023-06-12 | Aucune ; données « academic only » ✔ |
| gitlab.unige.ch/sip-group (API accessible, 12 projets publics) | dont **digital-twin** (absent de GitHub), **cdp_unsupervised_ad** refactorisé (2023-10-13), `stochastic-digital-twin` **vide** | 2023 | Aucune (« License TBD » pour digital-twin ; fork CUT sous BSD) |
| Hors organisation | romaroman/cdp-synthetics (+ dataset WIFS 2024, lien mort) ; **IvanOleksiyuk/cdp-dual-synthetics** (ICIP 2026, **MIT**, Snakemake, 7 appareils) ; LIRIS `anr-trustit/diffusion_based_cdp_authentication` (WACV 2026) | 2025–2026 | variable |

## 2. Tableau composant → rôle → verdict → effort

| Composant | Rôle | Verdict | Effort (M1) | Remarques |
|---|---|---|---|---|
| `pattern-reliability/lib/predictor_functions.py` | **Codebook BPC** : P_b(ω) et P(t̃=1\|ω) sur voisinages 3×3 (512), Otsu (+ vote 3×3 scanner), carte P_b(ω_ij) | **Adapter** : vectoriser (index = Σ 2^k·bits + `np.bincount`), ajouter l'échantillonnage | 4–6 h | Fidèle à l'Alg. 1 (WIFS 2022, arXiv 2212.07326) ; boucles Python lentes ; bug `squeeze` sur un batch de 1 ; padding = 1 (blanc) en prédiction, bords ignorés à l'apprentissage |
| `pattern-reliability/lib/cdp_metrics.py` | Métriques masquées : MSE, L1, Hamming, Pearson, LLS (= −moyenne de l'éq. 7 du papier) | Adapter | 1–2 h | SSIM annoncé mais absent ; un `mp.Pool` créé à chaque appel |
| `pattern-reliability/measure_metrics.py` (+ `.sh`) | Balayage de 37 valeurs de µ, ROC/AUC | Adapter (logique) | 2–3 h | **AUC non inversée** pour les distances ; **µ et le seuil choisis sur le test** ✔ (le papier dit « validation set ») ; `measure_metrics.sh` finit par **`shutdown -h now`** ✔ |
| Loaders, notebooks, `download_script.sh` | Données internes | **Réécrire** / référence | 2–4 h (nouveau loader) | Chemins en dur `/media/tuttj/phd_data/datasets/2023_Indigo_1x1_mobile` ✔, `gallager.unige.ch` ; **notebooks désynchronisés de la lib** (ne tournent pas) ; loader scanner cassé (KeyError) |
| `cdp-ml-fakes` (estimation U-Net + discriminateur, TF/Keras) | Attaque ML x → t̂ (méthode des faux d'Indigo 1×1) | Réécrire en PyTorch si besoin | 8–12 h | Plusieurs erreurs d'exécution visibles à la lecture. **Hors scope** pour nous (pas d'attaques) |
| `cdp-ml-fakes/authentication` | Jaccard/SSIM/corr/Hamming + OC-SVM / SVC | Adapter (idées) | 2–4 h | Fuite : le test inclut le train |
| `cdp_supervised_ad/src/simple.py` | ResNet-18 supervisé sur [t, y] empilés (Pulfer ICIP 2022) | **Adapter** comme baseline profonde | 3–5 h | Le « meilleur modèle » n'est jamais suivi ; fuite train/test ; normalisation [0,255] vs clamp gamma [I] |
| `cdp_unsupervised_ad` (GitHub ancien / GitLab refactor) | Jumeau t → x̂ + score d'anomalie (one-class) | Adapter (option) | 3–6 h | GitLab : `test_step` ne note que le dernier échantillon du batch ; nouvelle structure `rcod/<id>/<N images>` |
| `cdp_unsupervised_ad/src/scores.json` (25.5 Mo) | Courbes ROC précalculées | Réutiliser tel quel | 1–2 h | Seul artefact de résultats livré |
| GitLab `digital-twin` | U-Net/ResNet template↔imprimé ; TURBO/CycleGAN | Adapter (option) | 4–10 h | Hors de notre scope principal |
| `mobile-authentication-of-CDP`, `clonability-…` | Indigo Mobile 5×5, ICASSP 2019 | Ignorer | 0 | Imports cassés, données mortes |

**Pour notre projet** [D] : on réimplémente proprement le cœur BPC, environ 6–10 h, avec la vectorisation, l'échantillonnage, les tests et notre protocole sans sélection sur le test. Le code SIP sert de **spécification** et de contrôle croisé (mêmes conventions : padding blanc, bit de poids fort en haut à gauche, P(ω) = P(t̃ = blanc)). Seule baseline profonde envisagée : `simple.py` adapté, avec ses bugs corrigés.

## 3. Points d'attention

1. **Brevet et licence.** Le README de `pattern-reliability` s'intitule « **Predictor patent project** » ✔ ; la thèse cite le brevet WO2024126062A1 / EP 4 386 586 A1 (p. 147). Aucune licence sur le code CDP. ⇒ **Ne pas copier le code SIP dans notre repo public** sans accord écrit ; réimplémenter à partir des papiers, avec citation. Question à poser au labo.
2. **Mêmes biais d'évaluation dans le code que dans la thèse** [V] : seuils et µ choisis sur le test, AUC non inversée, échantillons d'entraînement dans le test (SVM, supervisé), seuil oracle pour Hamming (digital-twin). Cela confirme l'axe « évaluation honnête » de notre projet.
3. **Contrôle qualité important** [V] : `binarization_investigation.ipynb` montre **1145 échantillons utilisables sur 1440** (scanner run 1, iPhone run 1, Samsung run 1) ; `removed.csv` fusionné = 203 IDs. Les « 1440 triplets » de la thèse (p. 128) sont donc en pratique **~1145–1237**, et la sélection écarte les images floues. Ce n'est pas neutre pour la sur-dispersion (H1) : il faut demander la liste et étudier aussi les images écartées si elles sont fournies.
4. **Ce que le code révèle sur les données mobiles** [V] : structure `orig_phone/HPI55_printdpi812.8_printrun1_session1_InvercoteG/{iPhone12Pro|SamsungGN20U}_run{1..6}_ss100_focal12_apperture1/{rcod|rcod_hist}/000001.tiff`, faux dans `fake_phone/..._EHPI55/`, templates `orig_templates/rcod/`. Images mobiles **déjà à 1 pixel par symbole (228×228)** ; `rcod_hist` = version histogram-matchée.
5. **Résultat sauvegardé dans un notebook** [V] : Samsung → Samsung, 50 codes d'entraînement, 500 tests : min P_e ≈ 0.07 pour LLS et Hamming à µ ≈ 4e-3–6e-3, contre 0.12–0.28 sans masque. Ordre de grandeur cohérent avec la Table 5.3 (Samsung M-PLL 7.89–10.91 %).

## 4. Inventaire des données

| Dataset | Contenu | Taille | Accès (test du 2026-11-08) | Licence |
|---|---|---|---|---|
| **Indigo 1×1 mobile 2023** (thèse Ch4–6) | 1440 templates 228×228 ; HPI55 ; iPhone 12 Pro + Samsung Note 20 Ultra ; originaux + faux ML (EHPI55) ; 6 prises ; `rcod` et `rcod_hist` ; `removed.csv` | **9 619 533 080 octets** (dossier « 2023_Indigo_1x1_mobile », Wayback 2024-04-29) ✔ | Lien de la thèse `sipcloud…/s/tYKffnKNRgSwBAN` : **NXDOMAIN** ✔ ; non listé dans snf-it-dis | non précisée (même labo : académique) |
| **Indigo 1×1 base** (WIFS 2021) | 720 templates × 5 densités (30–50 %) ; HPI55 + HPI76 à 812.8 dpi ; scanner Epson V850 Pro 2400/6400 dpi, 16 bits ; 7200 originaux ; 2880 faux ML (f^{55/55}, f^{55/76}, f^{76/55}, f^{76/76}, densité 50 %) | non indiquée | `sipcloud…/s/TBzWKaCS77tcYPa` : **NXDOMAIN** ✔ | Académique uniquement, pas de redistribution ✔ |
| **Indigo Mobile** (WIFS 2021) | ~300 codes 5×5, HPI55, iPhone XS, 4 faux photocopie (RICOH / Samsung, papier blanc/gris) | non indiquée | `sipcloud…/s/94FFq8nKjMwtWG7` : NXDOMAIN | Académique |
| Indigo 1×1 variability (WIFS 2022) | README brouillon, **pas de lien** | - | - | - |
| WIFS 2024 synthetic CDP (Chaban) | orig/fake scan + phone (iPhone 12 Pro, iPhone XS, …, 7 appareils), N prises par CDP | non indiquée | `sipcloud…/s/LXocbF8LaBPJyrY` : NXDOMAIN | « available upon request » |
| ICASSP 2019 PGC | codes clonability | - | `cuicloud.unige.ch` : NXDOMAIN | - |
| **Scantrust CDP dataset** (Khermaza, Tkachenko, Picard, WIFS 2021) - **externe** | Templates 52×52 (600 ppi), Canon IR-ADV C5535i 600 dpi, scan 2400 dpi (208×208) ; `unique_cdp` 5000 templates + originaux, faux des 1500 derniers par attaques d'estimation ; `batch_cdp` 50 CDP × 50 impressions + faux avec moyennage | **486 859 449 octets** ✔ (API Kaggle) | **Kaggle, accessible** ✔ (compte requis) | CC BY-NC-ND 4.0, académique ✔ |
| **CSGC (Saint-Étienne / LIRIS, Yadav et al. 2019)** - **externe** | Codes binaires aléatoires imprimés à 600 dpi (Xerox Phaser 6500), scannés Epson V850 à 2400 / 4800 / 9600 spi | **113 349 148 / 370 363 420 / 1 208 354 427 octets** ✔ | **HTTP 200** ✔ (`https://www.univ-st-etienne.fr/graphical-code-estimation/CSGC_scan2400spi.zip` etc.) | « academic use only », citer Yadav et al. IH&MMSec 2019 |

Zenodo et HuggingFace : aucun miroir ✔. La partie scanner d'Indigo 1×1 base a été utilisée par Atoki et al. (WACV 2026) : 6 classes × 720 ✔, sans lien de données.

**Scantrust** est le seul jeu CDP public avec de vrais faux ; il devient notre premier jeu de travail. **CSGC** reste optionnel.

**Ce que CSGC apporterait** [D] : c'est une **vraie** chaîne impression–scan de codes binaires aléatoires, publique et en ligne aujourd'hui. Sans faux ML, mais avec des templates : le papier entraîne des réseaux d'estimation, donc des paires (template, scan) existent probablement ; c'est à vérifier en ouvrant le zip de 113 Mo. On peut y **ajuster un codebook BPC et tester H1** (sur-dispersion, corrélation spatiale) et la **calibration H3 sur de vrais originaux**. Les faux seraient alors simulés. Ce n'est pas un CDP industriel (imprimante laser bureautique 600 dpi, pas HP Indigo), d'où une moindre valeur « domaine ». Mais cela lève l'objection « tout est synthétique ». **Téléchargement non effectué** : il faut l'accord de l'équipe (113 Mo, usage académique).

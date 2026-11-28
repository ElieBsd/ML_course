# Cadrage scientifique du Projet 2 (CS-433) - CDP et modèle BPC (thèse J. Tutt)

Équipe : Elie Bussod, Gabin Prunet, Antoine Mandly. Labo hôte : SIP (UNIGE), Prof. S. Voloshynovskiy, mentor V. Kinakh.
Rédigé le 2026-11-08. Rendu du projet : jeudi 2026-12-17, 16:00.
Fichiers associés (même dossier, voir annexe B) : `thesis-notes.md` (fiches détaillées par chapitre, pages exactes), `code-audit.md` (audit du code SIP et inventaire des datasets), `literature-survey-detail.md`, `verifications.md`.

Conventions : « p. N » renvoie au numéro de page imprimé de la thèse (page PDF = N + 27). [F] = fait vérifié dans la source ; [D] = déduit par nous ; [?] = incertain. Notation : t template binaire, y capture, t̃ = Otsu(y), δ_ij = 1{t̃_ij ≠ t_ij}, P_b(ω) probabilité de flip du pattern 3×3 ω chez les originaux, Q_b(ω) chez les faux. Comme dans la thèse (p. 29), P_fa = probabilité d'accepter un faux, P_miss = probabilité de rejeter un original.

---

## 0. Résumé exécutif (1 page)

> **Décision de l'équipe (2026-11-08) : variante A, figée.** Nous faisons la question Q1 complète (H1 + H2 + H3) sur le **jeu public Scantrust**, qui est notre jeu principal. Le jeu Indigo de la thèse est un **bonus** : s'il arrive à temps, on ajoute la reproduction des chiffres de la thèse et le cross-device téléphone ; sinon on fait sans, et le projet reste complet. Version vulgarisée pour l'équipe : `projet-explique.md`.

**Question.** *Les garanties du modèle BPC tiennent-elles sur des données réelles et indépendantes ?* Nous visons une authentification CDP **calibrée, sans faux à l'entraînement, et robuste à la variabilité de capture**. Trois hypothèses testables :
- **H1, critique du modèle** : les flips réels sont sur-dispersés par rapport au modèle binomial du BPC (effet « qualité de l'image » ou « qualité de l'impression », corrélations). L'indépendance (4.6) n'est jamais testée ; la thèse en fait une piste explicite (p. 138).
- **H2, score** : un score dérivé comme test localement le plus puissant contre une famille générique de faux (score LMP, pondéré par la fiabilité, avec correction de l'effet image) réduit P_fa à P_miss = 1 % par rapport à PLL et aux métriques masquées. Il ne demande aucun faux réel.
- **H3, calibration et généralisation** : les seuils « théoriques » du BPC ne tiennent pas leur P_miss nominal ; un seuil conforme sur des originaux réservés le tient. Sur des attaques non vues, les méthodes supervisées (S4 de la thèse, logistique, SVM, k-NN, CNN) se dégradent plus que les scores sans faux (conjecture p. 133).

**Données.**
- **Jeu principal : Scantrust CDP dataset** (Kaggle ; Khermaza, Tkachenko, Picard, WIFS 2021). 487 Mo, CC BY-NC-ND 4.0, accessible maintenant. 5000 templates 52×52 avec originaux ; faux issus de plusieurs attaques par estimation ; 50 CDP imprimés 50 fois.
- Pourquoi c'est un avantage et pas un pis-aller :
  - autre imprimante (bureau 600 dpi contre HP Indigo industrielle) : on teste si l'idée de la thèse se transfère, ce que la thèse demande (p. 139) et que le LIRIS conteste sans l'avoir mesuré ;
  - plusieurs types d'attaques, donc un vrai protocole « attaque non vue » ;
  - impressions répétées, donc le test le plus direct de H1 ;
  - jeu public : n'importe qui peut reproduire nos résultats.
- **Bonus : Indigo 1×1 mobile** (le jeu de la thèse, 9.6 Go), demandé au labo. Il apporterait la reproduction des Tables 5.3 et 6.1 et le cross-device iPhone ↔ Samsung.
- Les chiffres exacts de la thèse ne sont pas reproductibles sans Indigo : on le dit clairement dans le rapport. On reproduit **l'effet** (gain des patterns fiables sur le comptage simple) sur Scantrust. Un simulateur piloté par les codebooks publiés dans la thèse (Fig. 4.7, 4.8 et 6.4 sont vectorielles, extraction vérifiée) sert seulement à vérifier le pipeline et à balayer des paramètres.

**Scope en une liste.**
1. Réimplémenter le BPC (codebook, PLL, masques) et retrouver sur Scantrust l'effet principal de la thèse ; si Indigo arrive, reproduire aussi les Tables 5.3 et 6.1.
2. Diagnostiquer les écarts au BPC : dispersion, effet image ou impression, corrélation spatiale, corrélation entre impressions.
3. Implémenter les scores :
   - sans faux : Hamming, ℓ1, pcor, PLL, masqués, famille pondérée, LMP, LMP profilé ;
   - références « oracle », avec faux : LRT plug-in, logistique L2/L1, SVM, k-NN sur codebooks, petit CNN.
4. Fixer les seuils à partir des originaux seulement : analytique BPC, analytique corrigé, conforme.
5. Évaluer honnêtement :
   - splits groupés par template, hyperparamètres jamais choisis sur le test ;
   - P_fa à P_miss fixé, avec IC ;
   - attaque non vue (Scantrust) ; cross-device (Indigo, si reçu).
6. Hors scope : nouvelles impressions, attaques génératives, jumeaux numériques profonds, conception de templates, application mobile.

**Planning** (détail §6.3 ; version simple dans `projet-explique.md`).

| Semaine | Dates | Livrable / jalon |
|---|---|---|
| S1 | 11-09 → 11-15 | Mail au labo (lun. 11-09) ; repo + tests ; Scantrust téléchargé, chargé, binarisé ; BPC réimplémenté ; premiers chiffres |
| S2 | 11-16 → 11-22 | H1 (impressions répétées) ; seuils fixés sur originaux ; baselines supervisées ; Indigo chargé s'il est arrivé |
| S3 | 11-23 → 11-29 | H2 (nouveau score) ; H3 (attaque non vue) ; squelette LaTeX + figures ; **mer. 11-25 : dernier jour pour intégrer Indigo** ; Q&A 11-26 (optionnel) |
| S4 | 11-30 → 12-06 | Robustesse et ablations ; baseline CNN (timebox) ; mail de résultats au labo (12-02) ; **gel des expériences dim. 12-06** |
| S5 | 12-07 → 12-13 | Brouillon complet jeu. 12-10 ; relecture ; test de reproductibilité depuis un clone propre |
| S6 | 12-14 → 12-17 | Polish ; **soumission mar. 12-15 au soir** ; deadline jeu. 12-17 16:00 |

**Prochaines actions (2026-11-09 → 11-15).** La répartition par personne est à décider en équipe ; celle du §6.3 est une proposition.
1. Lun. 11-09 : envoyer le mail à Vitaliy (§6.9), en copie Joakim : scope + demande du jeu Indigo (§4.4).
2. Créer un compte Kaggle et **télécharger Scantrust** ; inventorier (dossiers, nombre de faux par attaque : la fiche annonce « 6 attaques » mais « 4 dossiers ») ; loader + binarisation (Otsu + vote 4×4 → 52×52).
3. Repo GitHub (structure §6.5), `docs/ai-usage-log.md`, `docs/ethics-canvas.md`, tests, seeds.
4. Réimplémenter le BPC : `patterns.py`, `codebook.py`, `scores.py` (Hamming, PLL, masques) + tests.
5. `metrics.py` (ROC, AUC, P_err^min, P_fa à P_miss, intervalles de confiance) et `splits.py` (groupés par template).
6. Tous : lire les pages « étape 1 » de la thèse (liste dans `projet-explique.md`).
7. Dim. 11-15 : point d'équipe d'une heure ; premiers chiffres Scantrust (comptage simple vs PLL vs masque).

---

## 1. Contexte, sources lues, méthode

- **Projet** (description officielle, `references/project2_description.pdf`) [F] : 30 % de la note. Rapport LaTeX de 4 pages au maximum ; annexe autorisée, références hors limite. Section **« Ethical risks » de 200 à 400 mots**, hors limite et notée. **Annexe obligatoire sur l'usage d'IA.** Code Python reproductible : lien vers le commit final, README, données ou script de téléchargement. Critères : *solid comparison baselines* (« Start with a very basic baseline »), *reproducibility* (hyperparamètres et leur justification), *scientific novelty and creativity* (quel problème précis, pourquoi, comment, erreur avant/après), *ethics*, *writeup quality*. La difficulté est prise en compte ; le labo hôte aide à noter le mérite domaine.
- **Thèse** lue en entier, chapitres 1–7, bibliographie et annexe A (175 p. PDF). Fiches détaillées dans `thesis-notes.md`. Figures clés regardées en image : 1.6, 4.5, 4.8, 5.8, 5.9, 6.3, 6.4, 6.5, 6.6.
- **Code SIP** : cloné en lecture seule, jamais exécuté. Voir `code-audit.md` et la synthèse §3.
- **Cours** : index `docs/lectures/*.md` (lectures 01–08) et `docs/schedule.md` (S9–S14). Cartographie en annexe A.
- **Littérature 2022–2026** : recherche web (moi-même + un sous-agent), synthèse §5.1.
- **Notes de travail** : tenues au fil de l'eau pendant l'analyse, recopiées dans ce dossier (`thesis-notes.md`, `verifications.md`).

---

## 2. Ce que la thèse établit, et ce qu'elle ne prouve pas

### 2.1 Résumé par chapitre (détails et pages dans `thesis-notes.md`)

| Ch. | Contenu | Résultat principal [F] | Point faible principal [D] |
|---|---|---|---|
| 3 (p. 37–76) | Jumeau numérique DL : 2 U-Net enc/dec, perte cyclique (3.7). Authentification multimétrique ; classifieur entraîné sur des faux synthétiques. Indigo Mobile (300 templates, faux photocopie). | Entraîné sans vrais faux : P_err^min ≤ 2.5 % (λ = 25, Table 3.5, p. 72). **Énorme variabilité selon la seed** (f2g : 16.07 / 0.00 / 3.93 %, Table 3.6, p. 74). | « we selected the best performing classifiers » (p. 72) ; seuil oracle ; N_train = 120 ; faux de type photocopie seulement. |
| 4 (p. 77–98) | **Modèle BPC** : localité (4.4), stationnarité (4.5), **indépendance a posteriori (4.6)** ; P_b(ω) par comptage (4.8), patterns 3×3 (512) ; PLL = Σ log π_ij (4.9). Indigo 1×1 base (1440 templates, HPI55/76, iPhone 12 Pro, Samsung Note 20 Ultra, scanner 2400 dpi ; faux ML). | Les codebooks sont stables entre appareils et imprimantes ; les faux sont toujours au-dessus (Fig 4.7–4.8). N = 50 enrôlements suffisent (ℓ1 < 1 %, p. 92). PLL ≫ métriques standard, **sauf Samsung** (p. 94). | (4.6) jamais testée. Ch4 ne donne aucun chiffre (histogrammes et ROC seulement). Contrôle qualité qui écarte les images floues (p. 87), taux non précisé. |
| 5 (p. 99–116) | Codebook de référence (« predictor channel ») ; schémas PLL et **masques** 1{P_b ≤ µ}. | **Table 5.3 (p. 112)** : iPhone, PLL 1.88 %, M-d_H 0.87 %, M-PLL 0.80 %, contre ~20 % pour les métriques standard ; Samsung, M-PLL 7.89–10.91 %. SVM 1-classe masquée 2.30 % (iPhone). | µ = 0.01 « found empirically » (p. 107) et Fig 5.8 tracée sur le test. **Hyperparamètres SVM « optimized on the testing set »** (p. 113). Pas d'écart-type ; seuil oracle. |
| 6 (p. 117–136) | Test de Hamming par pattern (binomial), PLL = cross-entropy (6.17), LRT par pattern (6.19), γ_crit (6.25) ; agrégations S1–S4 ; multi-shot (6 prises). | **Table 6.1 (p. 135)** : single-shot AD S1 20.29 %, S2 0.36 %, S3 3.07 %, S4 (SVM 2 classes) 0.10 % ; multi-shot S4 0.00 %. Théorie ≈ empirique par pattern (Fig 6.3). | k « optimal » lu sur une courbe calculée sur le test. Garanties asymptotiques en L_ω → ∞ (alors que L_ω ≈ 100). **En multi-shot, l'empirique est bien moins bon que la théorie** (Fig 6.3 bas) : signe direct de dépendance, non quantifié. La LRT globale n'est pas évaluée. |
| 7 (p. 137–140) | Pistes futures explicites. | (i) **fonction de corrélation à deux points / relâcher (4.6)** (p. 138) ; (ii) **stationnarité** (p. 138–139) ; (iii) **cross-device « largely unexplored »** (p. 139) ; (iv) coefficients S4 ↔ théorie de l'information ; (v) **design de templates** (p. 140). | - |

### 2.2 Ce qui est solide [D]
- **L'idée centrale est physiquement juste et simple** : la fiabilité d'un symbole dépend de son voisinage (dot gain, asymétrie noir/blanc). Un codebook de 512 nombres, estimé par comptage sur 50 images, porte l'essentiel du signal discriminant contre des faux ML. Le passage de ~20 % à ~1 % d'erreur (Table 5.3) est trop grand pour n'être qu'un artefact de protocole.
- **Le cadre est interprétable et peu coûteux.** Il se prête à de vraies analyses statistiques, ce qui n'est pas le cas du jumeau DL : le Ch3 montre lui-même son instabilité.
- **La thèse est honnête sur ses limites** : instabilité du DL (p. 66, 74), indépendance « certainly not fully true » (p. 138), S4 qui demande des faux (p. 133).

### 2.3 Ce qui est discutable : nos angles d'attaque [D]
1. **Pas de point de fonctionnement déployable.** Toute la thèse reporte P_err^min = min_τ (P_miss + P_fa)/2 (2.31) avec un seuil choisi a posteriori sur les données évaluées. Or le Defender n'a pas de faux (p. 48, p. 113), et l'usage réel fixe P_fa ou P_miss (la thèse cite elle-même Neyman–Pearson et les médicaments, p. 30). Le seuil « fixé sur validation » est décrit (p. 104) mais jamais utilisé dans les résultats.
2. **Sélection sur le test** : µ (p. 107 ; Fig 5.8), hyperparamètres SVM (p. 113 : écrit explicitement), k des agrégations (Fig 6.6 → Table 6.1), « meilleur classifieur » (p. 72). Les chiffres sont donc des bornes optimistes. Le cours dit exactement l'inverse (lecture 04 : on ne règle jamais rien sur le test, et Hoeffding ne vaut que pour un f indépendant du test set).
3. **Pas d'incertitude.** Aucun écart-type ni IC. Avec 500 paires de test, 0.80 % correspond à environ 4 erreurs sur 500 par classe ; IC 95 % de Clopper–Pearson ≈ [0.22 %, 2.04 %] par classe (≈ [0.35 %, 1.57 %] sur les 1000 décisions). M-PLL (0.80) et M-d_H (0.87) sont indiscernables ; S4 à 0.10 %, c'est une seule erreur. [D] par calcul.
4. **Hypothèse (4.6) jamais testée**, alors qu'elle sous-tend toute la théorie du Ch6. Trois indices de violation dans la thèse elle-même : (a) multi-shot empirique bien moins bon que la prédiction (Fig 6.3) ; (b) Samsung, « higher variability … blur and focusing » (p. 92), où PLL tombe au niveau des métriques standard (p. 94) ; (c) le contrôle qualité qui retire les images floues (p. 87) suggère des effets globaux par image.
5. **Une seule famille d'attaque** (binarisation deepnet + réimpression sur la même imprimante). La conjecture « S4 échouera sur des faux inconnus » (p. 133) n'est pas testée. La généralisation cross-device est partielle (codebook croisé seulement, Table 5.3), le cross-printer en mobile est absent.
6. **Détails mineurs** (sans effet sur nos conclusions) : la granularité des P_err du Ch3 (multiples de 0.357 % = 1/280) suggère 140 tests par classe, pas 180 (p. 69). Coquille ρ = 0 / ρ = 1 (p. 126–127). Bayes (2.3) sans P(A) (p. 22). La note 6 p. 87 dit les patterns non uniformes alors qu'ils le sont exactement pour p = 0.5.

### 2.4 Simulation jouet préliminaire (la nôtre, pour tester la plausibilité de H1–H3)
Il s'agit de **notre code, sur un monde fictif** (`annex-scripts/bpc_sanity.py`) : 512 patterns, P_b log-uniforme, faux Q_b = P_b + 0.03·√P_b·(1−2P_b), effet image logit ~ N(0, σ²), codebook appris sur 50 images. Ce ne sont **pas** des résultats sur données réelles.

| σ (effet image) | P_fa à P_miss = 1 % : PLL | masqué µ = .01 | LMP | LMP profilé | LRT « oracle » (indép.) | P_miss réalisé du seuil analytique (nominal 1 %) |
|---|---|---|---|---|---|---|
| 0 | 0.014 | 0.10 | 0.33 | 0.40 | 0.008 | 6.8 % |
| 0.2 | 0.88 | 0.61 | 0.43 | **0.29** | 0.86 | 18.8 % |
| 0.4 | 0.97 | 0.90 | 0.79 | **0.45** | 0.96 | 22.8 % |

À retenir. (i) Une variabilité de qualité par image, même modérée, suffit à faire chuter les scores non masqués et la LRT qui suppose l'indépendance. (ii) Elle invalide aussi les seuils « prouvables » ; même sans elle, l'erreur d'estimation du codebook sur 50 images suffit à décalibrer le seuil analytique. (iii) Profiler le décalage par image restaure beaucoup de puissance. (iv) La pondération optimale dépend du modèle d'attaque : sans effet image, w = p^(−1/2) donne P_fa = 0.000. Ce paramètre doit donc être choisi **sans le test**. Tout cela reste à confirmer sur données réelles, et c'est précisément H1–H3.

---

## 3. Audit du code SIP (synthèse ; détail dans `code-audit.md`)

Détail dans `code-audit.md` (FR) et `code-audit-detail.md` (EN, sous-agent, numéros de ligne).

- **Ce qui existe** : `sip-group/snf-it-dis-code` (instantané de 2023, 5 commits), `snf-it-dis` (READMEs de datasets), GitLab UNIGE (12 projets publics, dont `digital-twin` absent de GitHub). Hors organisation : ICIP 2026 `IvanOleksiyuk/cdp-dual-synthetics` (MIT), WIFS 2024 `romaroman/cdp-synthetics`, LIRIS WACV 2026.
- **Le cœur BPC** (`pattern-reliability/lib/predictor_functions.py`, ~460 lignes NumPy) implémente exactement l'Alg. 1 : codebook 3×3, Otsu (+ vote 3×3 au scanner), carte P_b(ω_ij), masques, métriques masquées. Rien n'échantillonne le modèle. **Verdict : réimplémenter** proprement (vectorisé, avec échantillonnage, tests), 6–10 h, en gardant ses conventions comme spécification.
- **Problèmes vérifiés** :
  - aucune licence sur le code CDP ;
  - README « **Predictor patent project** » : brevet → ne pas copier le code dans un repo public sans accord ;
  - chemins en dur vers le disque de J. Tutt et le serveur `gallager` ;
  - notebooks désynchronisés de la lib ;
  - `measure_metrics.sh` finit par `shutdown -h now` ;
  - µ et seuils choisis sur le test, AUC non inversée ; d'autres dépôts ont des fuites train/test.
- **Données révélées par le code** : la structure exacte du jeu mobile 2023 (`orig_phone/HPI55_…/{iPhone12Pro|SamsungGN20U}_run{1..6}…/{rcod|rcod_hist}/000001.tiff`). Surtout, **~1145 échantillons utilisables sur 1440 par prise** après contrôle qualité (`removed.csv`, 203 IDs fusionnés).
- **Baselines réutilisables** :
  - `cdp_supervised_ad/src/simple.py` (ResNet-18 supervisé, après correction de bugs, 3–5 h) ;
  - en option, le jumeau `cdp_unsupervised_ad` (one-class) ;
  - `scores.json` (courbes ROC précalculées) pour comparer sans données.

---

## 4. Données

### 4.1 Accès : tests du 2026-11-08 [F]
- `sipcloud.unige.ch` renvoie **NXDOMAIN** sur le résolveur local et sur 8.8.8.8, 1.1.1.1 et 9.9.9.9. Le nom n'existe plus dans le DNS public : ce n'est pas un simple timeout, `curl` échoue avec « could not resolve host ». Le serveur a probablement été décommissionné, ou n'est plus visible que depuis le réseau UNIGE. [D]
- Wayback Machine : la dernière capture de la racine date du 2025-01-07. Le lien donné dans la thèse (p. 86 note 4, p. 128 note 3), `https://sipcloud.unige.ch/index.php/s/tYKffnKNRgSwBAN`, capturé le 2024-04-29, pointait vers un dossier Nextcloud **« 2023_Indigo_1x1_mobile » de 9 619 533 080 octets (≈ 9.6 Go)**. Les fichiers eux-mêmes ne sont pas archivés.
- Aucun miroir des jeux SIP : Zenodo (0 résultat pour « copy detection pattern »), HuggingFace, DataCite, IEEE DataPort ; le dépôt gitee `weird_thing/cdp` est vide (sous-agent).
- **Seul jeu CDP public et accessible : Scantrust sur Kaggle** [F, API Kaggle] : `scantrust/copy-detection-pattern-dataset`, 486 859 449 octets, CC BY-NC-ND 4.0, version 4 du 2021-12-05. Le téléchargement exige un compte Kaggle gratuit (à créer par l'équipe).
- Indice utile : Atoki, Tkachenko et al. (WACV 2026, arXiv 2603.08998) ont travaillé sur « Indigo 1×1 Base ». Des tiers ont donc obtenu le dataset. À mentionner au labo seulement, pas à contacter directement.

### 4.2 Inventaire des datasets
| Dataset | Contenu | Taille | Accès au 2026-11-08 | Licence | Utilité pour nous |
|---|---|---|---|---|---|
| **Scantrust CDP dataset** (Khermaza, Tkachenko, Picard, WIFS 2021) | Templates **52×52** à 600 ppi, Canon IR-ADV C5535i 600 dpi, scan 2400 dpi (208×208, 4 px/symbole). `unique_cdp` : 5000 templates + 5000 originaux ; faux des 1500 derniers par attaques d'estimation (Otsu, unsharp+Otsu, FC2, FC3, FC4, BN-DNN ; fiche : « 6 attaques » mais « 4 dossiers », à vérifier) ; les 3500 premiers ont servi à entraîner l'attaquant. `batch_cdp` : 50 CDP × 50 impressions + 4 attaques avec moyennage | 487 Mo [F] | **Kaggle, accessible** [F] | CC BY-NC-ND 4.0, académique ; citer Khermaza et al. 2021 | **Jeu principal dès S1** : H1 (impressions répétées), H2, H3 (attaque non vue) |
| **Indigo 1×1 mobile 2023** (Ch4–6) **: bonus** | 1440 templates 228×228 ; HPI55 ; iPhone 12 Pro + Samsung Note 20 Ultra ; originaux + faux ML ; 6 prises ; version brute et histogram-matchée ; ~1145 utilisables par prise | 9.6 Go [F, Wayback] | Lien mort (NXDOMAIN) [F] | Académique [D] | **Bonus** : reproduction de la thèse, cross-device, 6 prises |
| **Indigo 1×1 base** (WIFS 2021) | 720 templates × 5 densités ; HPI55 + HPI76 (812.8 dpi) ; scanner V850 2400/6400 dpi ; 7200 originaux ; 2880 faux ML (4 types, densité 50 %) | ? | Lien mort [F] | Académique, pas de redistribution [F] | Faux inconnus, cross-printer (G4) |
| Indigo Mobile (WIFS 2021) | ~300 codes 5×5, iPhone XS, 4 faux photocopie | ? | Lien mort [F] | Académique | Non prioritaire |
| WIFS 2024 synthetic CDP | 7 appareils, N prises/CDP | ? | Lien mort [F] | Sur demande | Cross-device (bonus) |
| **CSGC Saint-Étienne** (Yadav et al. 2019) | Codes aléatoires 600 dpi (Xerox Phaser 6500), scans 2400/4800/9600 spi | 113 Mo / 370 Mo / 1.2 Go [F] | **En ligne, HTTP 200** [F] | « academic use only » | Optionnel (supplanté par Scantrust) : H1 sur un 3e canal impression–scan, de vrais originaux (faux simulés) |
| Codebooks publiés (Fig 4.7, 4.8, 6.4) | ~490 points/courbe, originaux et faux, scanner/iPhone/Samsung | - | Extraits du PDF vectoriel [F] | CC BY 4.0 (thèse) [F] | Simulation (vérification du pipeline, balayages) |

### 4.3 Ce dont nous avons **minimalement** besoin
- **Pour le bonus Indigo** : Indigo 1×1 partie mobile. Les **1440 templates** 228×228 ; pour iPhone 12 Pro **et** Samsung Note 20 Ultra, les originaux HPI55 et les faux ML, **les 6 prises** ; le format tel qu'utilisé au Ch6 (alignés, 228×228). Ordre de grandeur [D] : 1440 × (1 + 2 appareils × 2 classes × 6 prises) ≈ 36 000 images de 52 ko, soit environ 1.9 Go non compressé en 8 bits. C'est probablement le dossier de 9.6 Go cité plus haut.
- **Très utile** : la partie scanner (x55, x76 et les 4 faux f^{55/55}, f^{76/55}, f^{55/76}, f^{76/76}). Elle apporte le **cross-printer** HP Indigo et une seconde famille de **faux inconnus**, en plus de Scantrust.
- **Utile** : la liste des images écartées par le contrôle qualité (p. 87) ; savoir si l'histogram matching est déjà appliqué ; le script qui produit la Table 5.3.

### 4.4 Demande à adresser au labo (à copier dans le mail)
> Could you share the Indigo 1x1 dataset used in Chapters 4 to 6 of Joakim's thesis (the "2023_Indigo_1x1_mobile" share, about 9.6 GB, previously on sipcloud.unige.ch, which no longer resolves)? The minimum we need is the 1440 templates and the iPhone and Samsung originals and fakes for all 6 capture runs. If possible, also the scanner part (x55, x76 and the four fake types). Any transfer works for us (SWITCHdrive, a temporary link, a USB disk in Geneva). We will not redistribute the data: our repository will only contain a download script pointing to your link.

### 4.5 Que peut-on faire en synthétique ?
- **Le BPC est-il génératif ?** [D] Oui, mais seulement dans le domaine binaire. Pour un template t donné, on tire δ_ij ~ Bern(P_b(ω_ij)) indépendamment, d'où t̃ = t ⊕ δ. Il ne génère pas d'image en niveaux de gris : le binariseur (Otsu) et tout l'aval sont absorbés dans le codebook. Pour nos scores, qui travaillent tous sur t̃, c'est suffisant.
- **Faux simulés.** Deux options. (i) Utiliser le codebook des faux Q_b numérisé (Fig 4.8, 6.4). (ii) Composer deux canaux : erreur d'estimation de l'attaquant puis réimpression, t̃_f = BPC(t ⊕ e_A). La seconde produit naturellement Q_b > P_b, surtout sur les patterns fiables, ce qui est cohérent avec Fig 6.4.
- **Fidélité.** Bonne pour les statistiques d'ordre 1 par pattern, puisque les codebooks sont réels et numérisés. **Nulle** pour ce que le BPC ignore : effet image, corrélation spatiale, corrélation entre prises, non-stationnarité. Ce sont des paramètres libres qu'on balaie. Le synthétique ne peut donc pas **tester** H1 ; il sert à valider les estimateurs (retrouve-t-on σ quand on l'injecte ?) et à cartographier quand chaque méthode marche.
- **Données réelles déjà disponibles** : **Scantrust** (vrais CDP, vrais faux de plusieurs attaques, impressions répétées) est le premier jeu de travail. On ne dépend donc pas du synthétique pour H1–H3. **CSGC** (Yadav et al. 2019, en ligne) reste un complément optionnel : codes aléatoires imprimés au laser 600 dpi, sans faux ML.
- **Rôle du synthétique** : comparer aux chiffres Indigo de la thèse si ce jeu n'arrive pas, valider les estimateurs, et balayer les paramètres qu'on ne contrôle pas dans le réel.
- **Expériences contrôlées possibles** : (a) courbes de calibration des trois méthodes de seuil en fonction de σ, de N_enroll et de la corrélation ; (b) puissance des scores selon la force de l'attaque ε et le profil g(p) ; (c) validation du score LMP et de la dérivation, en vérifiant l'optimalité locale quand ε → 0 ; (d) taille d'enrôlement nécessaire. Option (stretch) : un simulateur physique en niveaux de gris (dot gain par flou et seuil aléatoire, flou de capture variable, bruit, Otsu) pour générer naturellement des corrélations spatiales.

---

## 5. Lacunes et questions de recherche candidates

### 5.1 État de l'art 2022–2026 (synthèse)
Synthèse : mes vérifications + un sous-agent (OpenAlex, arXiv, APIs Kaggle, Zenodo, HF, DataCite). Détail et URLs dans `literature-survey-detail.md` (EN). Les éléments marqués ✔ ont été revérifiés par moi.

**Lignée SIP**
- Attaque ML (WIFS 2021, arXiv 2110.02176) → variabilité d'impression (WIFS 2022, 2210.05343) → **BPC** (WIFS 2022, 2212.07326) → fiabilité des patterns (TIFS 2024) → **garanties NP** (WIFS 2024, 2409.17649 ✔ = Ch6) → CDP synthétiques physiques (WIFS 2024, 2410.02575 ✔) → **références « dual-synthetic » cross-caméra** (Oleksiyuk, Chaban, Voloshynovskiy, ICIP 2026, 2605.31292 ✔, code MIT).
- À noter : **V. Kinakh**, notre mentor, est coauteur de « Stochastic digital twin for CDP » (WIFS 2023, 2309.16866), qui utilise **le même jeu mobile** (iPhone 12 Pro, Samsung Note 20 Ultra, 1440 templates, HPI55). Il a donc accès à ces données.
- La thèse de B. Pulfer (UNIGE, soutenue le 2026-09-21) traite aussi des CDP (authentification supervisée sous imprimantes non vues).

**Groupe concurrent principal : LIRIS Lyon** (Tkachenko, Crispim-Junior, Kerautret ; ANR **TRUSTIT** 2024–2027)
- Objectif 1 du projet TRUSTIT : un **modèle appris des dégradations d'impression**. Cela recoupe directement Q2 ci-dessous.
- CDP-Sim (WIFS 2023) ; EBM one-class (AVSS 2025).
- **Diffusion/ControlNet** (WACV 2026, 2603.08998 ✔) : partie scanner d'Indigo 1×1 base, protocole « faux non vus » faible, pas de point de fonctionnement. Ils écrivent qu'un codebook par imprimante empêche la généralisation, sans le mesurer.
- **AVSS 2026** (2607.00609 ✔) : ControlNet one-class, seuil μ + σ sur des originaux. Il utilise **le score de Tutt TIFS 2024 comme baseline** (P_err 0.238 contre 0.055), sous un protocole multi-classe groupé à revérifier.

**Ancien et autres**
- Lille 2013–2014 (Phan Ho, Mai Hoang, Sawaya, Bas) : test NP, bornes de Chernoff, jeu minimax, et modèle de copie estimé à partir de faux (ICIP 2014 ✔).
- Scantrust (Khermaza, Tkachenko, Picard, WIFS 2021) : **dataset public sur Kaggle** (§4.2).
- Brevets d'optimisation de templates : Scantrust US12348692B2 ; UNIGE EP4386586A1 (masques de fiabilité ; revendication 12 : bits ECC dans les patterns fiables).
- Design de textures : Chen et al., TIFS 2025.

**Bilan de nouveauté** (sous-agent + moi)

| Idée | Verdict |
|---|---|
| (a) Modèle de canal paramétrique sur un voisinage plus large | Pas trouvé pour les CDP. Mais classique en halftoning (modèles d'imprimante sur voisinage), et c'est l'objectif de TRUSTIT : concurrence |
| (b) Données d'entraînement synthétiques tirées d'un modèle de canal | Pas trouvé pour les CDP |
| (c) NP / contrôle explicite des taux | **Théorie faite** (Tutt 2024, Phan Ho 2014) ; **calibration empirique en échantillon fini (conforme / NP) non faite** |
| (d) Transfert d'un codebook entre imprimantes, appareils ou sessions | Pas mesuré |
| (e) Templates guidés par la fiabilité | Seulement des brevets |
| (f) Courbes d'apprentissage selon le nombre d'originaux | Anecdotique |
| (g) LRT BPC contre DL dans le même protocole | Partiel (AVSS 2026, côté LIRIS) |
| (h) IC sur P_miss / P_fa | **Rien** : au mieux ± écart-type. « 0 erreur sur 500 faux » laisse une borne supérieure à 95 % de ≈ 0.6 % (règle de 3, unilatérale ; 0.74 % en Clopper–Pearson bilatéral) |

Nos propres recherches ne trouvent ni test **LMP / score de Rao** pour le BPC, ni étude de **sur-dispersion / corrélation** des flips.

**Garde-fou important** (rappelé par le sous-agent, et juste) : calibrer sur des originaux contrôle **P_miss**, pas P_fa. P_fa se mesure sur des faux réels, ou se borne sous une hypothèse de modèle de faux. Notre protocole fait les deux, en les distinguant.

### 5.2 Croisement lacunes × littérature × cours × critères

| Lacune (source) | Déjà publié ? | Outils du cours | Valeur pour la note |
|---|---|---|---|
| Indépendance (4.6) non testée ; corrélation à 2 points demandée (p. 138) | Non trouvé (recherche « overdispersion / beta-binomial / spatial correlation » : vide) | MLE (03c), modèle logistique (05b), tests | Nouveauté + rigueur |
| Seuils et métriques non déployables, réglage sur le test (Ch5–6) | Seuil par modèle statistique : vieux brevet (USPTO 7937588) ; **pas de conformal pour les CDP** | Validation/CV, Hoeffding, « never tune on test » (04a) | Baselines solides, reproductibilité |
| Faux inconnus / S4 supervisé (p. 133) | Atoki et al. WACV 2026 affirment généraliser à des faux non vus (diffusion, multi-classe imprimante) ; Lille 2014 estime le modèle de copie à partir de faux | Logistique, SVM, k-NN, CNN (05–08) | Comparaison équitable avec ML |
| Cross-device « largely unexplored » (p. 139) | Oleksiyuk, Chaban, Voloshynovskiy ICIP 2026 (enrôlement par CDP + traducteur DL) : autre paradigme | Biais de distribution (04) | Généralisation |
| Pondération µ / k ad hoc (Ch5–6) | Pas de LMP/score de Rao pour le BPC trouvé ; Lille 2014 : LRT avec modèle de copie estimé à partir de faux | MLE, gradient de la log-vraisemblance | Nouveauté « propre » |
| Multi-shot moins bon que prévu (Fig 6.3) | Non trouvé | Décomposition de variance | Analyse fine |
| Design de templates (p. 140) | Non trouvé | - | Non validable sans imprimer |

### 5.3 Cinq questions candidates

**Q1 (recommandée). Calibrée, sans faux, robuste à la sur-dispersion : les garanties BPC à l'épreuve des captures réelles.**
- *Contribution au domaine* : premier test empirique de l'hypothèse d'indépendance du BPC. Un score sans faux, dérivé de principes (LMP), qui unifie masques, PLL et Hamming. Les premiers chiffres « déployables » (P_fa à P_miss fixé, seuil sans faux) avec IC.
- *Hypothèses testables* : H1–H3 du résumé.
- *Protocole* : §6.2.
- *Baselines* : trivial (d_H, ℓ1 sur tout le template) ; standards (ℓ2, pcor) ; thèse (PLL, M-d_H, M-PLL, µ = 0.01) ; oracle avec faux (LRT plug-in Q_b, logistique/SVM sur codebooks, CNN).
- *Métriques* : P_fa à P_miss ∈ {1 %, 5 %} ; P_miss réalisé ; AUC, EER, P_err^min (pour comparer à la thèse) ; IC.
- *Risques* : données Indigo absentes (sans gravité : Scantrust est le jeu principal) ; petits templates Scantrust (52×52, soit ~5 occurrences par pattern et par image : moins de puissance par image) ; H1 négative (σ ≈ 0), auquel cas on garde H3 et un résultat négatif publiable : « le BPC est bien calibré » est aussi une contribution.
- *Calcul* : négligeable, du NumPy sur des comptes de patterns.
- *Faisabilité* : environ 150–170 h (§6.3).
- *Lien cours* : MLE, logistique, validation et CV, Hoeffding, SVM, CNN (baseline), régularisation (lissage du codebook = MAP).

**Q2. Le BPC comme modèle statistique appris : localité, stationnarité, effet image.**
On remplace la table 3×3 par une régression logistique (ou un petit CNN) qui prédit le flip à partir d'un voisinage 5×5, de la position et d'un effet image, puis on compare par log-vraisemblance held-out.
- *Contribution* : critique quantitative de chaque hypothèse (p. 138–139). **Concurrence directe** : le projet ANR TRUSTIT (LIRIS) a pour premier objectif un modèle appris des dégradations d'impression.
- *Risque* : le gain en log-vraisemblance peut ne pas se traduire en authentification.
- *Lien cours* : très fort (logistique, régularisation, biais–variance, CNN).
- **Faisable** (~150 h) ; nécessite des données réelles. Une partie (effet image) est absorbée dans Q1/H1.

**Q3. Bruit d'impression contre bruit d'acquisition, et fusion multi-prise.**
On exploite les 6 prises : corrélation intra-classe par pattern, règle de fusion optimale, nombre de prises nécessaires pour un P_fa cible.
- *Contribution* : explique l'écart de la Fig 6.3. Utile en pratique (UX mobile).
- *Risque* : sujet étroit pour 4 pages ; dépend entièrement des 6 prises.
- Bonne sous-expérience de Q1.

**Q4. Entraîner sans faux réels grâce à des attaques simulées à partir du BPC.**
On génère des faux binaires par composition de canaux, on entraîne logistique/SVM/CNN, et on teste sur de vrais faux.
- *Contribution* : version stable et explicable du Ch3, qui était instable.
- *Risque* : l'écart sim-to-real peut tout invalider. Un CNN sur images demande un générateur en niveaux de gris, ce qui est hors portée.
- Utilisable dans Q1 pour **choisir les hyperparamètres sans faux**.

**Q5. Conception de templates à partir des garanties par pattern (p. 140).**
- *Contribution* potentiellement forte, mais **non validable** sans imprimer et capturer de nouveaux CDP. Ce serait de la théorie pure sous un modèle non validé.
- **Non recommandée.**

### 5.4 Classement

| Critère (poids) | Q1 | Q2 | Q3 | Q4 | Q5 |
|---|---|---|---|---|---|
| Apport réel au domaine (3) | ●●● | ●●● | ●● | ●● | ●●● |
| Robustesse au retard des données (3) | ●●● (Scantrust dispo) | ●● (Scantrust) | ● (6 prises Indigo) | ●● | ●●● |
| Faisabilité 150–180 h (2) | ●●● | ●● | ●●● | ●● | ● |
| Lien avec le cours / lisibilité pour les correcteurs (2) | ●●● | ●●● | ●● | ●●● | ● |
| Risque de « déjà fait » (2) | faible | **moyen (TRUSTIT/LIRIS vise un modèle appris de l'imprimante)** | faible | moyen (Ch3, ICIP 2026) | moyen (brevets Scantrust, UNIGE) |
| Valeur pour le labo (2) | ●●● (valide ou nuance leurs garanties) | ●●● | ●● | ●● | ●●● |

**Recommandation (retenue par l'équipe) : Q1**, avec deux ajouts : Q3 comme analyse secondaire (6 prises Indigo et 50 impressions Scantrust), et Q4 comme outil de sélection d'hyperparamètres sans faux.
**Choix figé (2026-11-08) : variante A sur Scantrust**, Indigo en bonus s'il arrive avant le 2026-11-25. Toutes les hypothèses sont testées sur données réelles ; sans Indigo, on perd seulement la reproduction chiffrée de la thèse et le cross-device téléphone.

---

## 6. Cadrage de Q1

### 6.1 Scope

**Titre provisoire** : *Do printing-channel guarantees survive real captures? Calibrated, fake-agnostic authentication of copy detection patterns on two datasets.*

**À comprendre (tous, semaine S1)**
- Le cycle de vie CDP et le jeu à trois joueurs, les attaques S1–S3 (p. 12–14).
- Le BPC : hypothèses (4.4)–(4.6), codebook (4.8), PLL (4.9) (p. 81–85).
- Les tests du Ch6 : binomial, cross-entropy, LRT, γ_crit (p. 120–127).
- Neyman–Pearson, ROC, P_err^min (p. 28–32).
- Côté cours : MLE (03c), validation et Hoeffding (04a), logistique (05b).

**À lire (pages exactes)**

| Qui | Pages | Pourquoi |
|---|---|---|
| Tous | p. 10–16 | CDP, attaques |
| Tous | p. 28–32 | Tests, ROC, P_err |
| Tous | p. 77–98 | Ch4 en entier |
| Tous | p. 99–116 | Ch5 en entier |
| Tous | p. 117–136 | Ch6 en entier |
| Tous | p. 137–140 | Pistes futures |
| Antoine | p. 37–76 | Ch3 : baseline CNN, instabilité, classifieurs sans faux |
| Elie | p. 21–36 | Ch2, pour la notation |

Papiers :
- Tous : [68] TIFS 2024 (version publiée du Ch4–5) et [69] arXiv 2409.17649 (Ch6).
- Antoine : [61] Pulfer ICIP 2022 (classifieur supervisé) et [46] Taran EURASIP 2023 (one-class).
- Gabin : [44] Chaban WIFS 2022, arXiv 2210.05343 (variabilité d'impression) ; Khermaza, Tkachenko, Picard WIFS 2021 (dataset Scantrust, HAL hal-03507376) et la fiche Kaggle.
- Elie : Lille ICIP 2014 (LRT avec modèle de copie estimé) et EUSIPCO 2014.
- Tous, en survol : Atoki WACV 2026, Atoki AVSS 2026 (baseline Tutt) et Oleksiyuk ICIP 2026 (état de l'art 2026).

**À réutiliser**
- Le code SIP **comme spécification** (conventions du codebook, métriques masquées), sans copie tant que la question de licence et de brevet n'est pas réglée (§3). Éventuellement `cdp_supervised_ad/src/simple.py` pour la baseline CNN, avec l'accord du labo.
- scikit-learn (logistique, SVM), PyTorch (baseline CNN) et OpenCV ou scikit-image (Otsu, histogram matching), tous cités dans le rapport.

**À reproduire (sanity checks, tolérance = même ordre de grandeur ou IC qui se recouvrent)**
- Scantrust : le constat du papier source, à savoir que le taux d'erreur binaire (Hamming) sépare mal originaux et faux d'estimation, attaque par attaque.
- Si Indigo est reçu : convergence du codebook à N = 50 (Fig 4.9, p. 93).
- Table 5.3, iPhone/Samsung : PLL, M-d_H et M-PLL, et ~20 % / ~30 % pour d_H, ℓ1, ℓ2 et pcor.
- Table 6.1, AD single-shot : S1 ≈ 20 %, S2 ≈ 0.4 %.
- Le protocole est celui de la thèse (50 enrôlements, 500 paires de test, seuil oracle) ; seule cette reproduction l'utilise. Sans Indigo, on fait la même chose sur le semi-synthétique, mais seulement comme vérification du pipeline, pas comme résultat.

**À améliorer (contributions)**
- Seuils sans faux et calibrés : analytique, analytique corrigé, conforme.
- Score LMP pondéré par la fiabilité, et sa version profilée qui corrige l'effet image.
- Évaluation honnête : hyperparamètres choisis sur la validation, sans faux ; points de fonctionnement ; IC ; cross-device et faux inconnus.

**À créer**
- Le diagnostic de sur-dispersion : estimation de σ par jeu et par appareil, corrélation spatiale des résidus de flip, corrélation intra-classe sur les 6 prises (Indigo) et les 50 impressions (Scantrust).
- Le simulateur semi-synthétique à partir des codebooks numérisés.
- Un pipeline reproductible.

**Hors scope, avec la raison**
- Nouvelles impressions ou captures : pas d'accès aux imprimantes industrielles, délai.
- Attaques génératives (U-Net, diffusion) et faux nouveaux : temps, calcul, question éthique (double usage) ; le labo et Atoki 2026 le font déjà.
- Jumeau numérique profond ou méthode principale « tout DL » : instabilité documentée au Ch3, calcul ; le DL sert seulement de baseline.
- Design de templates (p. 140) : non validable sans impression.
- Authentification par empreinte individuelle avec enrôlement de chaque CDP (ICIP 2026) : autre paradigme.
- Application mobile, alignement et détection des CDP dans la photo brute : les données arrivent déjà alignées.
- Patterns 5×5 / modèle logistique complet (Q2) : stretch goal seulement, si tout est fini le 2026-12-01.

### 6.2 Protocole expérimental

**Données et prétraitement.**
- **Scantrust** (dès S1).
  - `unique_cdp` : 208×208, 4 px par symbole. Otsu global puis vote majoritaire 4×4 → t̃ 52×52 (analogue du vote 3×3 de la thèse au scanner, p. 87). Ablation : moyenne 4×4 puis Otsu.
  - `batch_cdp` : 50 templates × 50 impressions (+ faux), pour H1.
- **Indigo 1×1 mobile** (dès réception) : iPhone et Samsung, HPI55, 1440 templates (≈1145 utilisables par prise après contrôle qualité), 6 prises. Pipeline de la thèse : histogram matching (`rcod_hist`) et Otsu, sans vote car 1 px par symbole. Plus la partie scanner si elle est fournie.
- Ablation : avec ou sans histogram matching. On consigne le nombre d'images écartées et la raison.

**Unité statistique et splits (sans fuite).**
- L'unité est le **template n**. Toutes ses prises, impressions et appareils restent dans le même bloc ; on évite ainsi la fuite « même impression physique en train et en test ».
- **Scantrust.** Les faux n'existent que pour les templates 3501–5000 ; les originaux 1–3500 ont servi à entraîner les attaques de Scantrust, ce qui ne pose pas de problème côté défenseur.

| Bloc | Origine | Taille | Rôle |
|---|---|---|---|
| E (enrôlement) | originaux 1–3500 | 50 ; ablation 10 / 100 / 500 / 2000 | Codebook |
| C (calibration) | originaux 1–3500, disjoints de E | 1000 | Seuils |
| V (validation) | paires (x, f) parmi 3501–5000 | 500 | Hyperparamètres ; entraînement des méthodes supervisées |
| T (test) | paires (x, f), disjointes de V | 1000 | Évaluation finale |

  - On fait **20 tirages** de la partition V/T, et aussi de E/C.
  - **Attaque non vue** : les méthodes supervisées s'entraînent sur V avec les faux d'une attaque a, et se testent sur T avec chaque attaque b ≠ a (leave-one-attack-out).
- **Indigo.** Partition des 1440 templates à chaque répétition (20 tirages) :

| Bloc | Taille | Rôle |
|---|---|---|
| E (enrôlement) | 50 | Comme la thèse ; ablation 10 / 25 / 100 / 200 |
| C (calibration) | 300 originaux | Seuils |
| V (validation) | 290 | Hyperparamètres |
| T (test) | 500 paires | Évaluation, comme la thèse |

- Le test T ne sert **qu'une fois par configuration figée**. Seeds fixées et versionnées.

**Sélection des hyperparamètres (µ, γ, k, lissage), deux régimes rapportés.**
1. *Sans faux* (réaliste) : sur V, avec seulement des originaux et des faux simulés (Q4 : composition de canaux à partir du codebook E).
2. *Oracle-validation* : sur V, avec les vrais faux de V. On mesure ainsi le coût de ne pas avoir de faux.
- Jamais sur T. La thèse est reproduite à part, avec son protocole.

**Scores comparés** (tous orientés « grand = suspect », calculés sur t̃) :
- B0, trivial : d_H sur tout le template ; ℓ1 sur l'image.
- B1, standard : ℓ2, pcor.
- B2, thèse : PLL, M-d_H et M-PLL (µ = 0.01, puis µ choisi sur V).
- **Ours-1** : famille pondérée w = p^(−γ), centrée et réduite, γ choisi sur V.
- **Ours-2** : score LMP (g ≡ 1 et g = √p) et GLRT 1-D.
- **Ours-3** : LMP profilé, qui corrige l'effet image.
- Références avec faux (oracle, non déployables) : LRT plug-in avec Q_b estimé sur des faux d'enrôlement ; logistique L2, **logistique L1 (sélection apprise de patterns)**, SVM linéaire (= S4) et k-NN sur les codebooks par échantillon ; SVM 1-classe sur les codebooks masqués (reproduction de la Table 5.4) ; option : petit CNN supervisé sur les images (Colab, timebox de 10 h).

**Seuils (à partir des originaux seulement).**
- (a) Analytique BPC : Z ~ N(0,1), ou binomial exact sous indépendance.
- (b) Analytique corrigé de la dispersion : variance gonflée par φ̂, ou σ̂ du modèle à effet image estimé sur E.
- (c) **Conforme** : quantile ⌈(1−α)(|C|+1)⌉/|C| des scores de C. La garantie P_miss ≤ α vaut en échantillon fini sous échangeabilité ; elle est cassée en cross-device, ce qu'on mesure justement.

**Métriques.**
- *Principale* : **P_fa à P_miss nominal = 1 %**, avec le seuil (c) fixé sur C, mesurée sur T. Secondaires : la même chose à 5 %, et le P_miss réalisé sur T pour chaque méthode de seuil (calibration).
- *Comparabilité avec la thèse* : AUC, EER, P_err^min (seuil oracle, étiqueté comme tel).
- *Graphes* : courbes DET / ROC en échelle log ; diagramme de calibration (α nominal en x, P_miss réalisé en y).

**Incertitude.**
- IC de Clopper–Pearson à 95 % pour chaque taux.
- Bootstrap **groupé par template** (2000 tirages) pour l'AUC et les différences entre scores.
- Comparaisons appariées (même T) par bootstrap apparié ou McNemar.
- Moyenne ± écart-type sur les 20 partitions.
- Règle de rapport : un écart sans IC disjoint ou sans test apparié significatif n'est pas présenté comme une amélioration.

**Diagnostics H1.**
- (i) Statistique de dispersion de Pearson par pattern sur les originaux de E ∪ C : φ̂_ω = moyenne de (D − Lp)²/(Lp(1−p)), comparée à la loi de référence obtenue en simulant sous BPC (bootstrap paramétrique).
- (ii) σ̂ du modèle logit à effet image, par appareil, avec IC par bootstrap.
- (iii) Corrélation des résidus r_ij = δ_ij − P_b(ω_ij) en fonction de la distance (1 à 5 symboles), c'est-à-dire la « fonction à deux points » de la p. 138.
- (iv) Corrélation intra-classe des flips : entre les 6 prises d'une même impression (Indigo : part impression contre part capture) et **entre les 50 impressions d'un même template** (Scantrust `batch_cdp` : variabilité impression à impression, ce qui teste directement l'indépendance entre symboles et l'effet « par impression »).
- Prédictions falsifiables : φ̂ > 1 sur les deux jeux ; corrélation intra-template entre impressions > 0 (Scantrust) ; σ̂(Samsung) > σ̂(iPhone) (Indigo).

**Protocoles de généralisation (justifiés par la thèse p. 133 et p. 139).**
- (G0, Scantrust) **Attaque non vue** : leave-one-attack-out sur les attaques d'estimation (Otsu, unsharp+Otsu, FC2/FC3/FC4, BN-DNN) ; plus les attaques avec moyennage de `batch_cdp`.
- (G0', Scantrust ↔ Indigo) **Cross-dataset** : le profil P_b(ω) et la pondération optimale γ se transfèrent-ils d'une technologie d'impression à l'autre (Canon laser 600 dpi contre HP Indigo 812 dpi) ? C'est une réponse directe à « one codebook per printer » (Atoki 2026) et à la p. 139.
- (G1) Même appareil.
- (G2) Cross-device : codebook et seuil sur iPhone, test sur Samsung, et inversement.
- (G3) Cross-prise : calibration sur la prise 1, test sur les prises 2 à 6.
- (G4, si scanner) Faux inconnus : méthodes supervisées entraînées sur f^{55/55}, testées sur f^{76/55}, f^{55/76} et f^{76/76} ; cross-printer : codebook x55, test x76.

**Ablations.**
- N_enroll (10 / 25 / 50 / 100 / 200).
- Lissage du codebook (aucun contre Jeffreys).
- γ, et µ contre γ.
- Histogram matching oui / non.
- Single-shot contre fusion des 6 prises (vote, somme des scores).
- Correction de l'effet image oui / non.

### 6.3 Plan semaine par semaine (2026-11-09 → 2026-12-17)

Rôles proposés, **à décider en équipe** (le fichier `projet-explique.md` donne le plan sans répartition) :
- **Elie** : modèle et théorie (BPC, scores, LMP, effet image), contact labo.
- **Gabin** : données et simulation (chargement, prétraitement, splits, codebooks numérisés, simulateur, 6 prises).
- **Antoine** : évaluation et baselines (métriques, IC, seuils conformes, logistique/SVM/CNN, figures), responsable éthique.
- Rédaction : chacun écrit la partie qu'il a construite ; Elie assemble.

Budget : environ 55 h par personne, ~165 h au total.

| Semaine | Elie | Gabin | Antoine | Jalon / décision |
|---|---|---|---|---|
| **S1** 11-09 → 11-15 | Lun. : mail au labo. `patterns.py` (index 3×3 vectorisé), `codebook.py` (+ lissage), `scores.py` (B0–B2, Ours-1/2) + tests ; note de dérivation LMP (2 p.) | **Scantrust** : téléchargement (Kaggle), inventaire, loader, binarisation 4×4, manifeste (template, classe, attaque, impression) ; puis numérisation des Fig 4.7 / 4.8 / 6.4 | Repo, CI pytest, configs, seeds ; `metrics.py` (ROC, AUC, EER, P_err^min, P_fa à P_miss, Clopper–Pearson, bootstrap groupé) ; `splits.py` ; log IA + canevas éthique | **M1 dim. 11-15** : premiers chiffres Scantrust (Hamming / PLL / masqué ; seuil oracle et conforme) |
| **S2** 11-16 → 11-22 | Modèle à effet image (MLE marginal Gauss–Hermite) + Ours-3 ; tests (retrouver σ injecté en semi-synthétique) | H1 sur `batch_cdp` (variabilité entre impressions, ICC) ; Indigo : téléchargement + prétraitement si reçu ; sinon simulateur semi-synthétique v1 | Seuils (a)/(b)/(c) + diagramme de calibration ; baselines logistique/SVM sur codebooks ; protocole leave-one-attack-out | Relance du labo si pas de nouvelles d'Indigo. **M2 dim. 11-22** : H1 Scantrust v1 + calibration v1 |
| **S3** 11-23 → 11-29 | H2 : comparaison des scores, sélection sur V sans faux et avec faux | H1 complet (dispersion, σ̂, corrélation 2 points) ; Indigo : reproduction Table 5.3 / 6.1 si reçu | H3 : calibration + attaque non vue (Scantrust), cross-device (Indigo) ; squelette LaTeX + figures 1–2 | **Mer. 11-25 : dernier jour pour intégrer Indigo (bonus).** Q&A jeu. 11-26 (optionnel). **M3 dim. 11-29** : résultats principaux v1 |
| **S4** 11-30 → 12-06 | Ablations N_enroll / γ / lissage ; GLRT ; transfert Scantrust ↔ Indigo (G0') | Multi-prise / multi-impression ; cross-prise (G3) | Baseline CNN (timebox 10 h, Colab) ; bootstrap final ; mail court de résultats au labo (mer. 12-02) | Q&A jeu. 12-03 (optionnel). **Gel des expériences dim. 12-06** |
| **S5** 12-07 → 12-13 | Sections méthode + théorie ; annexe dérivation | Section données + README de reproduction ; **test depuis un clone propre** (Colab) ven. 12-11 | Sections résultats + éthique (Digital Ethics Canvas) ; annexe IA | **Brouillon complet jeu. 12-10** ; relecture croisée ven. 12-11 ; relecteur externe sam. 12-12 |
| **S6** 12-14 → 12-17 | Polish, titre, abstract | Hash du commit final, archive des résultats | Vérification figures et références | **Soumission mar. 12-15 au soir** ; mer. 12-16 en réserve (pitch optionnel) ; deadline jeu. 12-17 16:00 |

Rituels :
- Sync de 30 min le dimanche soir, plus un point de 10 min après les labs du jeudi.
- Un tableau d'issues GitHub.
- Une PR par fonctionnalité, relue par un autre membre.
- Log IA tenu au fil de l'eau par chacun.

### 6.4 Points de décision explicites
- **Scantrust est le jeu principal dans tous les cas** (décision du 2026-11-08).
- **Mer. 11-25 : dernier jour pour intégrer Indigo.** S'il arrive avant, on ajoute la reproduction des Tables 5.3 / 6.1 et le cross-device. S'il arrive entre 11-26 et 12-02, seulement une mini-confirmation en fin de rapport. Après 12-02, on l'ignore.
- **Dim. 11-29.** Si H1 est négative (pas de sur-dispersion ni de corrélation), le récit se recentre sur H3 (calibration, attaque non vue, évaluation honnête) et sur la confirmation empirique du BPC hors de ses données d'origine. C'est un résultat positif pour le labo.
- **Dim. 12-06.** Gel des expériences. Tout ce qui n'est pas fini sort du rapport ; on le mentionne en perspective.

### 6.5 Architecture du repo

```
cdp-bpc-calibration/
├── README.md               # installation, téléchargement des données, `make all` → toutes les figures/tables
├── pyproject.toml          # dépendances épinglées (numpy, scipy, scikit-learn, scikit-image, matplotlib, pyyaml, torch optionnel)
├── configs/                # YAML : chemins, splits, seeds, hyperparamètres, une config par expérience
├── data/                   # .gitignore ; data/README.md (provenance, licence, checksums SHA-256)
├── scripts/
│   ├── download_data.py    # Scantrust via l'API Kaggle (identifiants de l'utilisateur) + Indigo depuis le lien du labo ; checksums
│   ├── digitize_codebooks.py   # SVG de la thèse → CSV (simulation)
│   └── make_figures.py
├── src/cdpbpc/
│   ├── io.py               # chargement, manifeste (jeu, template, appareil, classe, attaque, prise/impression)
│   ├── preprocess.py       # histogram matching, Otsu, vote k×k (3 : scanner Indigo, 4 : Scantrust)
│   ├── patterns.py         # index 3×3 vectorisé (Σ 2^k · décalages), bordures
│   ├── codebook.py         # comptage, lissage (Jeffreys/Laplace), codebook par échantillon
│   ├── scores.py           # Hamming, ℓ1, ℓ2, pcor, PLL, masqués, pondérés, LMP, GLRT, profilé, LRT
│   ├── overdispersion.py   # φ̂, modèle à effet image (MLE marginal), corrélation 2 points, ICC
│   ├── calibrate.py        # seuils analytiques, corrigés, conformes
│   ├── metrics.py          # ROC/DET, AUC, EER, P_err^min, P_fa à P_miss, IC, bootstrap groupé
│   ├── splits.py           # partitions groupées par template, répétées, seedées
│   ├── simulate.py         # BPC semi-synthétique + attaques simulées
│   └── baselines/          # logreg.py, svm.py, cnn.py (PyTorch)
├── experiments/            # un script par table/figure → results/*.json
├── tests/                  # pytest : index de patterns, codebook sur données simulées, LMP vs dérivée numérique,
│                           # métriques vs scikit-learn, test anti-fuite des splits, déterminisme des seeds
├── notebooks/              # EDA uniquement (pas de résultat du rapport ici)
├── report/                 # LaTeX (template du cours), figures générées
└── docs/                   # ai-usage-log.md, ethics-canvas.md, decisions.md (journal des choix)
```

Règles :
- Chaque nombre du rapport sort d'un script de `experiments/` à partir d'une config versionnée.
- Seeds globales fixées.
- Le repo ne contient pas les données, seulement le script de téléchargement.
- La structure est compatible avec le template LauzHack suggéré (Hydra optionnel).

### 6.6 Plan du rapport de 4 pages

1. **Introduction** (0.5 p.) : CDP ; BPC ; le problème précis (des garanties qui reposent sur l'indépendance, des évaluations à seuil oracle, un défenseur sans faux) ; nos 3 contributions.
2. **Modèle et méthodes** (1 p.) : BPC ; famille de scores pondérés et dérivation LMP (encadré) ; modèle à effet image et score profilé ; trois méthodes de seuil.
3. **Données et protocole** (0.6 p.) : Scantrust + Indigo (ou semi-synthétique), splits groupés, sélection sans test, métriques, IC.
4. **Résultats** (1.5 p.) :
   - **Fig. 1** : diagnostic de sur-dispersion (variance observée contre binomiale par pattern ; σ̂ par jeu, et iPhone vs Samsung si Indigo).
   - **Table 1** : reproduction thèse (P_err^min) puis P_fa à P_miss = 1 %, avec IC, pour B0–B2, Ours et les oracles ; same-device / cross-device.
   - **Fig. 2** : diagramme de calibration (analytique, corrigé, conforme).
   - **Fig. 3** : courbes DET en log.
   - **Table 2** : attaque non vue (Scantrust, leave-one-attack-out) et cross-device (Indigo), sans faux contre supervisé.
5. **Discussion et limites** (0.4 p.) : ce que cela change pour les « garanties prouvables », hypothèses restantes, portée.

Hors limite : Ethical risks (200–400 mots) ; annexe dérivation LMP et détails ; annexe usage de l'IA ; références.

### 6.7 Risques et mitigations

| Risque | Prob. | Impact | Mitigation |
|---|---|---|---|
| Données Indigo jamais reçues | Élevée | Faible (choix assumé : Scantrust est le jeu principal) | Scantrust dès S1 ; date limite d'intégration 11-25 ; demande précise ; relance + appel |
| Scantrust : petits templates (52×52, ~5 occurrences par pattern et par image), imprimante bureautique, licence ND | Certaine | Moyen | Scores agrégés (pas de tests par pattern) ; lissage du codebook ; ne pas redistribuer ni modifier le jeu, script Kaggle seulement ; citer Khermaza et al. |
| Données reçues mais format inattendu (non alignées, autre structure) | Moyenne | Moyen | Loader timeboxé (8 h) ; demander la structure dans le mail ; questions précises |
| H1 négative (pas de sur-dispersion) | Moyenne | Moyen | Récit recentré sur H3 + confirmation du BPC (D3) ; pas de sur-vente |
| Reproduction éloignée des chiffres de la thèse | Moyenne | Moyen | Documenter les différences (contrôle qualité, histogram matching, splits) ; nos baselines servent de référence interne |
| Score LMP instable (poids 1/p énormes) | Moyenne | Faible | Lissage du codebook, famille tempérée p^(−γ), écrêtage ; ablation |
| Labo peu disponible | Élevée | Moyen | Autonomie ; questions groupées et fermées ; un mail de résultats le 12-02 |
| Dérive de scope (Q2, CNN) | Moyenne | Moyen | Stretch goals explicites, timebox, gel le 12-06 |
| Correcteurs : « trop stat, pas assez ML » | Faible–moy. | Moyen | Cadrer comme modèles probabilistes (MLE, logistique) ; baselines ML (logistique, SVM, CNN) ; lien cours explicite |
| Plagiat / reproduction de la thèse | Faible | Élevé | Citer précisément ; réimplémentation propre ; code SIP cité si réutilisé |
| Mauvaise coordination à trois | Moyenne | Moyen | Rôles, PR relues, sync hebdo, `docs/decisions.md` |

### 6.8 Questions précises pour le labo
1. **Données** : nouveau lien pour le dataset Indigo 1×1 (partie mobile 2023, ~9.6 Go, et partie scanner) ? Conditions d'usage (citation, pas de redistribution) ?
2. **Format** : les images mobiles sont-elles déjà alignées et recadrées (228×228) ? L'histogram matching est-il déjà appliqué ? Que sont exactement les 6 « runs » (même impression recapturée, même session) ? Combien d'images ont été écartées par le contrôle qualité (p. 87), et la liste est-elle disponible ?
3. **Reproduction** : quel code ou commit produit les Tables 5.3 et 6.1 (`pattern-reliability/` ?) ? Les splits ou seeds utilisés sont-ils disponibles ?
4. **Scope** : l'angle « calibration sans faux + test de l'hypothèse d'indépendance » vous intéresse-t-il ? Y a-t-il un travail en cours au labo qui le recoupe (par ex. Oleksiyuk et Chaban 2026) ?
5. **Faux** : existe-t-il pour le mobile d'autres faux que HPI55 (par ex. réimpression HPI76, autre attaque) ?
6. **Calcul** : pas nécessaire pour le plan principal. Un accès GPU serait un bonus pour la baseline CNN.
7. **Contact** : Joakim peut-il faire un appel de 20 minutes la semaine du 2026-11-16 ?
8. **Propriété intellectuelle** : pouvons-nous publier dans notre repo public une réimplémentation du codebook et des masques (brevet EP 4 386 586 A1, code sans licence) ? Sinon, faut-il un repo privé ?
9. **Autres données** : utiliser en plus le jeu public Scantrust (Kaggle) vous convient-il ?

### 6.9 Brouillon de mail à Vitaliy (sobre, sans tiret long)

> **Subject:** CS-433 ML4Science project on CDP: proposed scope and data access
>
> Dear Vitaliy,
>
> We have read Joakim's thesis in full and would like to validate our project scope with you.
>
> Proposed question: do the guarantees of the BPC model hold on real captures? We plan to:
> 1. test the posterior independence assumption: per-image overdispersion, spatial correlations, and correlations across captures and across prints, as suggested on p. 138;
> 2. derive a fake-agnostic score from the BPC model, a locally most powerful test that generalises the reliability masks;
> 3. set thresholds from originals only, and report the false acceptance rate at a fixed miss rate with confidence intervals, on unseen attacks and across devices.
>
> Baselines: Hamming, PLL, masked metrics, and supervised SVM or logistic regression trained with fakes.
>
> Data: we start this week on the public Scantrust CDP dataset (Kaggle, WIFS 2021). It has fakes from several estimation attacks and repeated prints. For the thesis data, the sipcloud.unige.ch links no longer resolve. Could you or Joakim share the Indigo 1x1 mobile dataset of Chapters 4 to 6? It is also the one used in your WIFS 2023 stochastic digital twin paper. At minimum we need the 1440 templates and the iPhone and Samsung originals and fakes for the 6 runs (about 9.6 GB); ideally also the scanner part. Any transfer method is fine, and we will not redistribute the data.
>
> Four short questions:
> - Are the mobile images already aligned and histogram matched?
> - Which code reproduces Tables 5.3 and 6.1?
> - May we publish our own reimplementation of the codebook and masks in our public course repository, given the related patent?
> - Is anyone in the lab working on the same angle?
>
> If the Indigo data cannot be shared by 25 November, we will complete the study on Scantrust. We would then use a simulator built from the codebooks published in the thesis to compare with its numbers.
>
> Thank you for your help,
> Elie Bussod, Gabin Prunet and Antoine Mandly

### 6.10 Éthique et log IA (à démarrer dès S1)

**Section « Ethical risks ».** Nous recommandons la **situation 1** (un risque identifié).

- **Risque** : un déploiement trop confiant. Des seuils présentés comme « prouvables » mais mal calibrés feraient accepter des faux (P_fa sous-estimé) ou rejeter des produits authentiques.
- **Parties prenantes** :
  - les patients et consommateurs de produits critiques, comme les médicaments (la thèse donne elle-même cet exemple p. 30) ;
  - les marques et les vérificateurs ;
  - les détenteurs légitimes rejetés à tort (indirects) ;
  - les contrefacteurs (acteur adverse).
- **Évaluation** : nos mesures de calibration (P_miss réalisé contre nominal ; P_fa avec IC) sont exactement la métrique du risque. On s'appuie sur la littérature sur les médicaments falsifiés (rapport de l'OMS à citer) et sur le canevas.
- **Prise en compte** :
  - on rapporte des points de fonctionnement avec IC, jamais seulement P_err^min ;
  - on documente les conditions de validité (même appareil, même attaque) ;
  - on ne publie pas de code d'attaque.
- **Double usage** : savoir quels patterns trahissent un faux aide aussi l'attaquant. On reste dans ce que la thèse publie déjà et on informe le labo avant toute diffusion.
- **Pas de données personnelles.** Environnement : calcul négligeable, à mentionner.
- **Licences des données** : Scantrust est sous CC BY-NC-ND 4.0, Indigo est réservé à l'usage académique. Aucune redistribution ; le repo ne contient que des scripts de téléchargement.

**Mise en œuvre.**
- `docs/ethics-canvas.md` (Digital Ethics Canvas) rempli en S1, 1 h à trois, puis revu en S5.
- `docs/ai-usage-log.md` tenu dès le premier jour : date, outil, tâche, ce qui a été gardé, comment c'est vérifié. Y inclure **ce cadrage**, produit avec Claude puis vérifié par l'équipe.
- L'annexe IA du rapport en sera le résumé.

---

## 7. Confrontation avec les notes antérieures (phase 6)

Lu après avoir figé les phases 1 à 5 : `projects/project2/CLAUDE.md`, la section « Project 2 » de `docs/projects.md` et la mémoire `p2-repo-no-commits`. Ces fichiers n'ont pas été modifiés.

### 7.1 Ce qui converge
- **Domaine et base** : CDP, modèle BPC, codebook 3×3, PLL, masques, Ch6 (agrégations S1–S4, multi-shot). Le résumé de la thèse des notes antérieures est exact. Les chiffres concordent avec ma lecture : d_H 21 % → M-d_H 0.9 % sur iPhone, SVM 1-classe 21.9 % → 2.3 %.
- **Défaut méthodologique** : les notes signalaient déjà « ⚠ hyperparameters tuned on the test set » (Table 5.4). J'arrive au même constat, généralisé (µ, k, seuils oracle, P_err^min), et l'audit du code le confirme.
- **Protocoles** : faux non vus (leave-one-out), cross-device iPhone ↔ Samsung, cross-printer, CNN optionnel. Je les garde tous.
- **Pistes futures de la thèse** : les mêmes (cross-device, conjecture S4, relâcher l'indépendance façon Ising, non-stationnarité, design de templates).
- **Organisation** : démarrer sans données, journal IA dès le premier jour, canevas éthique tôt, ~50–60 h par personne, pas de commit dans le repo P2.

### 7.2 Ce qui diverge, et pourquoi

| Point | Notes antérieures | Ce cadrage | Raison |
|---|---|---|---|
| **Contribution centrale** | « Course-style ML on the 512-d codebook features with proper CV » : logistique, L1-logistique, SVM 1C/2C, k-NN, après reproduction | **Critique du modèle (indépendance), score sans faux dérivé (LMP), seuils calibrés et IC**. Le ML sur codebooks devient la famille de **baselines « oracle »** et le banc d'essai de H3 | (1) La thèse a déjà fait des SVM sur codebooks (Table 5.4) et une agrégation par SVM linéaire (S4, Table 6.1 : 0.10 % / 0.00 %) : peu de marge, et faible nouveauté si on ne fait que « mieux » valider. (2) Ces méthodes demandent des faux, que le défenseur n'a pas (p. 48, p. 113). (3) Le manque le plus net de la littérature est l'absence de point de fonctionnement et d'IC (bilan §5.1, idée h). (4) L'hypothèse (4.6) est la piste future n° 1 de la thèse (p. 138) et n'est pas traitée ailleurs. |
| **Données disponibles** | « Indigo 1x1 base (scanner subset public on sipcloud ; phone captures via the lab) » ; sipcloud « did not answer… test from EPFL/UNIGE network » | **Aucun jeu SIP n'est accessible** : `sipcloud`, `sip` et `cuicloud.unige.ch` sont **NXDOMAIN** sur les DNS publics (serveur retiré du DNS, pas un timeout). Le lien de la thèse visait un dossier public de 9.6 Go « 2023_Indigo_1x1_mobile » (Wayback 2024-04-29). | Vérifié avec 4 résolveurs et la Wayback Machine. C'est cohérent avec l'échec depuis l'EPFL ; l'échec via le VPN UNIGE, noté le 2026-10-28, suggère que le serveur n'existe plus du tout, pas seulement côté public. |
| **Jeu de secours** | Aucun | **Scantrust (Kaggle)** : 5000 CDP, vrais faux de plusieurs attaques, 50 × 50 impressions répétées, accessible maintenant. Plus le semi-synthétique à partir des figures vectorielles de la thèse. | C'est le **principal manque** des notes : il supprime le risque « zéro donnée réelle » et donne un protocole « attaque non vue » meilleur que le scanner Indigo. |
| **Réutiliser `pattern-reliability`** | « reproducing the codebook pipeline from snf-it-dis-code » | **Réimplémenter** (6–10 h) en le gardant comme spécification | Pas de licence ; README « Predictor patent project » ; notebooks désynchronisés ; loader scanner cassé ; repo P2 **public**. |
| **Relance des données** | « push Joakim harder only when the data become truly blocking » | Mail à Vitaliy le **lundi 11-09**, Scantrust en jeu principal, Indigo en bonus jusqu'au 11-25 | Vitaliy est coauteur du papier WIFS 2023 (stochastic digital twin) qui utilise **le même jeu mobile** : il peut sans doute le fournir sans Joakim. |
| **Date du code SIP** | « snf-it-dis-code (updated 2026-02) » | Dernier push 2023-06-23 (API GitHub) | Le champ « updated » de GitHub bouge avec les étoiles et les métadonnées ; le code n'a pas changé depuis 2023. |

### 7.3 Ce que les notes antérieures avaient raté ou sous-estimé
1. Le **jeu Scantrust** (Kaggle) et, à moindre degré, CSGC : la contrainte « données » était moins dure qu'elle n'en avait l'air.
2. La **cause** de l'échec d'accès (DNS retiré) : réessayer depuis un autre réseau ne servira à rien.
3. Les **≈ 20 % d'images écartées** par contrôle qualité (1145 sur 1440 par prise, d'après le code) : cela compte pour l'interprétation des chiffres de la thèse et pour H1.
4. Le **statut juridique du code** (aucune licence, brevet), sensible avec un repo public.
5. La **concurrence LIRIS / TRUSTIT**, qui travaille sur un modèle appris de l'imprimante et a déjà utilisé Tutt 2024 comme baseline (AVSS 2026), ainsi que les papiers SIP 2026 (ICIP).
6. L'**absence d'IC et de points de fonctionnement** dans tout le domaine : c'est la contribution la moins risquée et la plus valorisée par la grille de notation (« rigorous and fair measuring »).
7. L'atout des **figures vectorielles** (codebooks numérisables pour la simulation).

### 7.4 Ce que je reprends des notes antérieures
- La **régression logistique L1 sur les 512 features du codebook**, comme sélection apprise de patterns, à comparer au masque µ (S2) et à S4. C'est une bonne idée, désormais ajoutée aux références « avec faux » (§6.2). Elle donne une lecture intéressante : quels patterns la L1 garde-t-elle, et coïncident-ils avec P_b ∈ [1e-3, 2e-2] (p. 130) ?
- Le **k-NN** (cours 06b) comme baseline supervisée supplémentaire, peu coûteuse.
- Le cadrage « pas de supervision hebdomadaire » : nos questions au labo sont groupées et fermées (§6.8).

---

## 8. Degré de confiance et points incertains

| Affirmation | Statut | Comment lever le doute |
|---|---|---|
| Les chiffres et citations de la thèse (pages, tables) | [F] vérifiés dans le texte extrait et sur les figures | - |
| `sipcloud.unige.ch` n'existe plus en DNS public ; le lien de la thèse pointait vers 9.6 Go « 2023_Indigo_1x1_mobile » | [F] (4 résolveurs, Wayback) | Le labo peut avoir un autre lien interne |
| Les données Indigo arriveront | **Incertain** (Joakim ne répond pas ; Vitaliy les a probablement) | Sans impact sur le projet : bonus seulement |
| H1 (sur-dispersion réelle) | **Hypothèse**, motivée par 3 indices dans la thèse (Fig 6.3 multi-shot, Samsung p. 92–94, contrôle qualité p. 87) et par la simulation jouet | Diagnostic en S3 ; résultat négatif = résultat aussi |
| Gain du score LMP profilé sur données réelles | **Incertain** : montré seulement dans un monde jouet de mes hypothèses | H2 ; le récit tient même sans gain (calibration) |
| Dérivation LMP | [F] vérifiée numériquement (gradient analytique = différence finie, 2 familles g) | Relecture par un membre |
| Nouveauté : LMP/score de Rao pour le BPC, sur-dispersion, seuils conformes pour CDP | [D] pas trouvé dans nos recherches (et dans celles du sous-agent, §5.1) ; Lille 2014 traite « modèle de copie inconnu » autrement | Demander au labo (question 4) ; vérifier les papiers 2025–2026 du labo non indexés |
| Contenu exact de Scantrust (« 6 attaques » annoncées mais « 4 dossiers ») ; alignement des images | [F] métadonnées Kaggle ; contenu non ouvert | Télécharger en S1 (487 Mo) |
| Pertinence de Scantrust pour le labo (autre imprimante, jeu d'une entreprise concurrente) | [D] la thèse appelle d'autres datasets (p. 139) ; risque de réticence | Le dire dans le mail du 11-09 |
| Faisabilité 150–180 h | [D] estimation : NumPy léger, pas de GPU nécessaire | Réévaluer au jalon M1 |
| Accord labo sur le scope | **Inconnu** | Mail du 11-09 |
| Statut brevet / licence du code SIP | [F] mention « patent », aucune licence | Question au labo ; réimplémentation propre de toute façon |

---

## Annexe A - Méthodes du cours mobilisées (lectures 01–08 publiées ; à venir S9–S14)

| Élément du projet | Cours (sheet `docs/lectures/…`) | Usage |
|---|---|---|
| Estimation du codebook = MLE de Bernoulli par pattern ; lissage = MAP (prior Beta) | 03c max likelihood ; 03d régularisation | Codebook, effet image (MLE marginal) |
| Score LMP = gradient de la log-vraisemblance | 02 optimisation ; 03c | Dérivation |
| Séparation enrôlement / calibration / validation / test, répétitions, « never tune on the test set », Hoeffding pour l'erreur de test | 04a | Protocole, IC |
| Biais–variance (taille d'enrôlement, lissage, γ) | 04b | Ablations |
| Classifieur de Bayes ; régression logistique L2 (baseline supervisée = version discriminative de la LRT) | 05a, 05b | Baselines, discussion génératif contre discriminatif |
| SVM linéaire / RBF, SVM 1-classe (reproduction Table 5.4) ; k-NN (option) | 06a, 06b | Baselines |
| Kernels | 07a | SVM RBF |
| CNN, data augmentation, régularisation | 08b | Baseline profonde (Colab) |
| **À venir** : Adversarial ML (S9, 2026-11-11) | - | Discussion attaques / robustesse |
| **À venir** : Ethics & fairness (S10, 2026-11-17) | - | Section éthique |
| **À venir** : GMM / EM (S10–S11) | - | Option : mélange pour l'effet image |
| **À venir** : GANs + diffusion (S13, 2026-12-09) | - | Trop tard pour être central ; contexte (Atoki 2026) |

Méthodes externes, à citer : Otsu (1979), histogram matching (scikit-image), Clopper–Pearson, bootstrap, prédiction conforme (Vovk et al. ; Angelopoulos et Bates 2021, tutoriel), quadrature de Gauss–Hermite.

## Annexe B : fichiers du dossier `scoping/`

| Fichier | Contenu |
|---|---|
| `scoping-report.md` | Ce document |
| `projet-explique.md` | Version vulgarisée pour l'équipe : but, contribution, données, plan par semaine, pages à lire |
| `thesis-notes.md` | Fiches de lecture de la thèse, chapitre par chapitre (faits avec page, critiques), tests d'accès aux données, cartographie du cours |
| `code-audit.md` | Audit du code SIP et inventaire des datasets (FR) |
| `code-audit-detail.md` | Audit détaillé avec numéros de ligne (EN, sous-agent, vérifié par sondage) |
| `literature-survey-detail.md` | Revue de littérature 2021–2026 avec URLs, bilan de nouveauté (EN, sous-agent ; points clés revérifiés) |
| `verifications.md` | Journal de mes propres vérifications : littérature, Kaggle, WACV/AVSS 2026, simulation jouet, numérisation des figures |
| `annex-scripts/bpc_sanity.py` | Simulation jouet du §2.4 (NumPy seul) |
| `annex-scripts/digitize_check.py` | Preuve de faisabilité de la numérisation des codebooks (Fig 4.7 / 4.8, SVG via `pdftocairo -svg`) |


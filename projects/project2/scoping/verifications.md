# Journal de vérifications (2026-11-08)

Mes propres vérifications, complémentaires des sous-agents. Les scripts cités sont dans `annex-scripts/`.

# Vérifications bibliographiques faites moi-même (2026-11-08)
- arXiv 2409.17649 - Tutt & Voloshynovskiy, « Provable Performance Guarantees of Copy Detection Patterns » (WIFS 2024) = Ch6. Tests : Hamming, cross-entropy, NP-LRT par pattern ; agrégation. Pas de test LMP / pondération continue trouvée dans les résumés.
- arXiv 2603.08998 - Atoki, Tkachenko, Kerautret, Crispim-Junior, « Diffusion-Based Authentication of CDP: A Multimodal Framework with Printer Signature Conditioning », WACV 2026. Utilise **Indigo 1×1 Base** ; authentification = classification multi-classe d'imprimante, ControlNet ; « generalizes to counterfeit types not seen during training ». → preuve qu'un groupe externe (Lille/Saint-Étienne ?) a eu le dataset ; à contacter éventuellement ? Pas de lien code/data.
- arXiv 2605.31292 - Oleksiyuk, Chaban, Voloshynovskiy, « Authentication of CDP via Cross-Camera Dual-Synthetic Referencing », ICIP 2026 (mai 2026). Enrôlement de chaque CDP par une caméra contrôlée + traducteur DL template+capture → référence ; caméras mobiles hétérogènes ; ML attacks. Pas de lien data/code. → cross-camera = direction active du labo (2026).
- arXiv 2410.02575 - Chaban, Pulfer, Voloshynovskiy, « Assessing the Viability of Synthetic Physical CDP on Different Imaging Systems » (oct. 2024) : scanner + plusieurs téléphones, ROC.
- arXiv 2210.05343 - Chaban et al., « Printing variability of CDP », WIFS 2022 : 2 HP Indigo, variabilité intra-session négligeable, inter-session plus grande → stationnarité temporelle.
- EURASIP JIS 2023:4 - Taran et al., « Mobile authentication of CDP » (doi 10.1186/s13635-023-00140-5), one-class vs supervisé, 4 types de faux copy-machine.
- arXiv 2110.02176 - Chaban et al., « ML attack on CDP: are 1x1 patterns cloneable? » (WIFS 2021) - OC-SVM entraîné sur une imprimante échoue sur une autre (d'après résumé de recherche, à vérifier).
- arXiv 2110.01864 - Taran et al., « Mobile authentication of CDP: how critical is to know fakes? » (WIFS 2021).
- Lille (Bas, Sawaya, Mai Hoang, Phan Ho) : ICIP 2014 « Image model and printed document authentication: a theoretical analysis » (doi 10.1109/ICIP.2014.7026088) - modèle de copie inconnu **estimé à partir de faux observés** ; EUSIPCO 2014 « Authentication using graphical codes: optimisation of the print and scan channels » - jeu source/opposant, canaux Lognormal / Gaussienne généralisée ; thèse Phan Ho 2014. → le problème « modèle du faux inconnu » existe depuis 2014, mais traité en niveaux de gris et avec faux observés / minimax ; **pas** de test LMP / GLRT à un paramètre dans le domaine binaire BPC trouvé.
- Brevet USPTO 7937588 (visible authentication patterns) : seuil choisi en ajustant un modèle statistique de l'indice de qualité pour viser un taux de fausse alarme (« 1 in 10000 ») → idée de seuil analytique ancienne ; conformal non trouvé pour CDP.
- Recherche « overdispersion / beta-binomial / spatial correlation of bit errors » print-scan : **rien trouvé**.
- Zenodo API « copy detection pattern » : 0 résultat. HuggingFace datasets « copy detection », « indigo », « cdp » : aucun miroir pertinent.
- Google Scholar (lien de Slava) : redirection 302 (captcha) depuis notre réseau → non vérifiable ; très probablement la thèse.

# Simulation jouet (mon code : annex-scripts/bpc_sanity.py ; hypothèses arbitraires, PAS des résultats sur données réelles)
Monde : 512 patterns, P_b log-uniforme [1e-4, 0.6], L_ω ~ Poisson(100), faux Q_b = P_b + a·√P_b·(1−2P_b), sur-dispersion = décalage logit par image ~ N(0, σ²), codebook estimé sur 50 originaux (lissage Jeffreys), seuil = quantile 99 % de 300 originaux de calibration, test 500/500.
- a = 0.03, σ = 0 : P_fa @ P_miss=1 % : Hamming 0.34, PLL 0.014, masqué µ=0.01 0.10, LMP(w=1/p) 0.33, tempéré w=p^-0.5 **0.000**, LRT oracle 0.008. → la bonne pondération dépend du modèle d'attaque (LMP avec g(p)=√p ⇒ w ≈ p^-1/2 : cohérent).
- a = 0.03, σ = 0.2 : Hamming 0.94, PLL 0.88, LRT « oracle » (suppose l'indépendance) 0.86, masqué 0.61, LMP 0.43, **LMP avec décalage profilé 0.29**.
- a = 0.03, σ = 0.4 : PLL 0.97, LRT 0.96, masqué 0.90, LMP 0.79, **profilé 0.45**.
- Seuil analytique BPC (z, indépendance) visant P_miss = 1 % : P_miss réalisé **6.8 % (σ=0, à cause de l'erreur d'estimation du codebook sur 50 images), 18.8 % (σ=0.2), 22.8 % (σ=0.4)**. Seuil empirique (quantile) : 1–2.8 %.
Leçons (à confirmer sur données réelles) : (1) une variabilité de qualité par image suffit à faire chuter les scores non masqués et à invalider les seuils « prouvables » ; (2) les scores concentrés sur les patterns fiables sont robustes (explication mécaniste du succès du masquage et de l'échec relatif sur Samsung) ; (3) profiler un décalage global par image restaure beaucoup de puissance ; (4) le choix de la pondération est un vrai hyperparamètre qu'on ne peut pas régler sur le test.

# Atout vérifié pour la simulation : figures vectorielles de la thèse (2026-11-08)
- `pdfimages -list` : pas d'image raster sur PDF p.117, 118, 158, 159 → Fig 4.7, 4.8, 6.3, 6.4 sont **vectorielles**.
- `pdftocairo -svg` p.118 (Fig 4.8) : 10 polylignes de 478–498 sommets (≈ 512 patterns moins ceux à P_b = 0, non tracés en log), couleurs = séries (bleu original, vert/orange faux). Axe x : graduation majeure tous les 100 patterns = 69.49 unités → 0.6949/pattern, origine 58.977. Axe y log : grilles à y = 63.995 (10^-3) et 96.194 (10^-1).
- Exemple : premier point série bleue (x55 scanner, pattern 0) y = 68.125 → log10 P_b ≈ −2.74 → P_b ≈ 1.8e-3 (plausible pour le pattern tout noir).
- ⇒ On peut **numériser les codebooks réels publiés** (scanner x55/x76 + 4 faux, iPhone x/f, Samsung x/f, + nuage (P_b, Q_b) iPhone de Fig 6.4) et piloter une simulation BPC **semi-synthétique** fidèle aux statistiques publiées. Limite : ne contient ni la sur-dispersion ni les corrélations spatiales (paramètres libres à balayer), et L_ω par template n'est pas fourni.

# Atoki et al. WACV 2026 (arXiv 2603.08998, HTML lu 2026-11-08)
- Données : partie **scanner** d'Indigo 1×1 Base [Chaban 2021], 2 imprimantes (HP Indigo 5500/7600), 6 classes (HP55, HP76 authentiques ; HP55_55, HP55_76, HP76_76, HP76_55 faux), **720 échantillons/classe, 4320 au total** ; split 70/10/20 par template ; augmentation ×20. Pas d'URL de données. **Code public** : gitlab.liris.cnrs.fr/anr-trustit/diffusion_based_cdp_authentication.git (projet ANR TrustIT, LIRIS).
- Résultats : NCC/SSIM P_err ≈ 0.269–0.300 ; Chaban et al. Pix2Pix P_err ≈ 0.064 ; méthode P_err 0.023 (P_miss 0.005). « Unseen » : entraîné sur HP55, HP76, HP55_55, HP76_76, testé sur HP55_76, HP76_55 → P_fa 0.000. Pas d'ROC/EER, pas de point de fonctionnement ; classification fermée (closed-set).
- Limites/travail futur cités : un seul scanner ; 2 imprimantes ; « investigate training strategies that do not require counterfeit examples » → **conforte notre angle sans faux**.
- [I] Leur protocole « unseen » est faible (faux des deux imprimantes vus en train) ; pas de mobile.

# Vérification numérique de la dérivation LMP (mon code)
- ∂ℓ/∂ε|0 numérique vs analytique Σ w(δ−p), w = g(1−2p)/(p(1−p)) : 846.44465 vs 846.44464 (g≡1) ; 49.184484 vs 49.184484 (g=√p). ✔

# Numérisation des codebooks : preuve de faisabilité (annex-scripts/digitize_check.py, 2026-11-08)
- Fig 4.8 (PDF p.118), 4 panneaux : 10 courbes, 478–498 points ; index de pattern retrouvé à ±0.015 près (entiers 0–511) ; y log calibré par les grilles 1e-3 / 1e-1.
- Médianes P_b : x55 scanner 3.5e-2 ; x76 scanner 6.8e-2 ; iPhone 9.1e-2 ; Samsung 1.2e-1 ; faux plus élevés (8.3e-2 – 1.6e-1).
- Les zéros sont tracés à ~1e-7 (epsilon) : 5–9 patterns par courbe d'originaux (cohérent avec « P_b = 0 » pour 511, 255, 447, p.89). 14–34 patterns absents par courbe (probablement non observés / NaN).
- Cohérence croisée : les courbes d'originaux de Fig 4.7 (p.117) ont exactement les mêmes n et médianes que dans Fig 4.8 ✔.

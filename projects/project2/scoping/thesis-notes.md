# Fiches de lecture - thèse J. Tutt (UNIGE 2026, thèse N° 5965)

Source : `ML-2026-Project2/references/Tutt_2025_PhD_thesis_CDP.pdf` (175 p. PDF).
Titre EN : "Mathematical Model of Printing-Imaging Channel for the Authentication of Copy Detection Patterns".
Archive ouverte UNIGE, doi 10.13097/archive-ouverte/unige:192628, licence CC BY 4.0 (PDF p.1). Directeur : S. Voloshynovskiy.

**Convention de citation : « p. N » = numéro imprimé de la thèse ; PDF = N + 27** (p. 1 = PDF 28).
Légende : [F] fait vérifié (avec page) ; [I] mon interprétation ; [?] incertain.

## Structure (TOC, PDF 14-16)
- Ch1 Introduction p.1–19 ; Ch2 Background maths p.21–36 ; Ch3 Deep learning model (TURBO / digital twin) p.37–76 ;
  Ch4 BPC model p.77–98 ; Ch5 Authentication via BPC p.99–116 ; Ch6 Provable guarantees p.117–136 ;
  Ch7 Conclusion p.137–140 ; Références p.141–146 ; Annexe A publications p.147+.

## Ch1 - Introduction (p.1–19)
[F] CDP inventés par J. Picard 2004 [16] : matrice binaire à entropie max (p.12). Cycle de vie = jeu à 3 joueurs Defender/Attacker/Verifier (Fig 1.6, p.12–13). Le Defender imprime au max de résolution de PrintD ; l'impression est « information lossy » (p.12).
[F] 3 stratégies d'attaque (p.13–14) : (S1) photocopieuse 600–2400 dpi ; (S2) scan HR ≥2400 dpi + post-traitement ; (S3) ML : l'attaquant a des paires {(t_n,x_n)} (1000–5000 échantillons) imprimées sur matériel similaire, entraîne un réseau t̂ = f(x). « Hamming distance as low as 5% » vs 20–30 % pour méthodes simples (p.14).
[F] Datasets publics produits grâce au projet SNF [47] : scanner [41–44], mobile [45,46] (p.13).
[F] Contributions (p.18–19) : Ch3 → brevet [60], 4 conf [61–64], journal [65] ; Ch4–5 → brevet [66], conf [67] best paper WIFS 2022, journal [68] ; Ch6 → [69] best paper WIFS 2024.
[I] Le chapitre est surtout un état de l'art qualitatif (Table 1.1 = notes subjectives 1–3, p.9, sans méthodologie). Pas utile pour nous sauf la terminologie des attaques et du jeu à 3 joueurs.

## Ch2 - Background (p.21–36)
[F] Convention clé (p.29) : H0 = original, H1 = fake. **Type I = P_fa (faux accepté)**, **type II = P_miss (original rejeté)** - convention inversée par rapport à la stat classique (où type I = rejet de H0 vrai). NP : on contraint P_fa ≤ α et on minimise P_miss (eq 2.26–2.28, p.30). Note 3 p.30 : contrefaçon de médicaments → contrôler P_fa en priorité.
[F] ROC(τ) = (P_fa(τ), 1−P_miss(τ)) (2.29) ; AUC ; **P_err(τ) = (P_miss+P_fa)/2 (2.30), P_err^min = min_τ P_err(τ) (2.31)** (p.31). C'est LA métrique principale de la thèse.
[I] Critique : P_err^min est calculé avec le seuil oracle choisi sur les données évaluées → biais optimiste ; ne correspond à aucun point de fonctionnement NP. Aucun intervalle de confiance n'est défini. Avec n=300 originaux, la résolution d'un taux d'erreur est ~0.3 % et un IC binomial à 95 % sur un 0 % observé va jusqu'à ~1 % (règle de 3 : 3/300).
[F] Erreurs mineures de rédaction : Bayes (2.3) écrit P(A|B)=P(B|A)/P(B) (manque P(A)) p.22 ; « unbiased » défini comme lim E = θ (= asymptotiquement sans biais) p.26. Sans conséquence.
[F] Info-théorie (p.33–35) : entropie, MI, KL, cross-entropy, chaîne de Markov, DPI (2.41).

## Ch3 - Deep learning model of printing-imaging channel / TURBO (p.37–76)
**Questions (p.40)** : (Q3.1) un encodeur-décodeur DL peut-il modéliser le canal ? (Q3.2) améliore-t-il l'authentification (multimétrique) ? (Q3.3) des augmentations synthétiques peuvent-elles servir de « faux » pour entraîner un classifieur binaire sans vrais faux ?
**Modèle** [F] t ∈ {0,1}^{L×L}, x ∈ [0,1]^{kL×kL} (p.41). Métriques (3.1–3.4) : ℓ1, ℓ2 normalisés (t sur-échantillonné ×k), Pearson, Hamming d_H(t,t̃) après alignement par synchro-markers + **Otsu** (p.42). Deux U-Net : enc: t→x, dec: x→t (3.5–3.6) ; perte cyclique L_DE = λ1 ℓ1(t̃,t)+λ2 ℓ1(x̂,x), L_ED = λ3 ℓ1(x̃,x)+λ4 ℓ1(t̂,t) (3.7, p.43) - inspiré pix2pix [56] ; TURBO [60,65].
**Schémas d'authentification** [F] (a) multimétrique (p.45–46) : vecteur d_y ∈ R^14 (5 non-deep + latents + reconstructions, p.64) → classifieur one-class (OC-SVM, etc.) ; (b) classifieur binaire x_ref vs x̃ = enc(t) synthétique (p.48).
**Données** [F] Indigo Mobile [62] (Taran et al., déc. 2021) : 300 templates 66×66 i.i.d. p=0.5 ; HP Indigo 5500 812 dpi ; iPhone XS ; 5×5 px/symbole → 330×330 px ; x_ref + 2e capture x ; 1200 faux **copy-machine** (pas ML) : f1w,f1g (RICOH MP C307, papier blanc/gris), f2w,f2g (Samsung CLX-6220FX) (p.49). Prétraitement : crop central 256×256, normalisation, rotations 90°, flips, gamma ∈ {0.5..1.2} (p.51).
**Hyperparamètres** [F] U-Net filtres down [64,128,256,512×5], up [...], tanh renormalisé ; 180 epochs, batch 20 (p.52). Stratégies de poids Table 3.1 (p.54) ; « We discovered empirically that putting a heavy weight on ℓ1(x,x̂) gives the best result » (p.52) → **choix empirique, sans validation séparée mentionnée**. Classifieur : 3 conv 5×5 [32,16,8], avgpool 3, FC [392,256,128,64,16,2], BCE, Adam lr 1e-4 β=(0.5,0.999), 100 epochs, batch 21 (p.55).
**Splits** [F] N_train = 120, test = 180 (p.69 ; aussi 120 pour l'encodeur, p.58, p.64).
**Résultats** [F]
- Table 3.2 (p.59) : ℓ1(t,x) = 0.260±0.020 réel vs 0.244±0.005 synthétique (ρ=0.1) → les jumeaux ont **4× moins de variance** que le réel ; ℓ1(x,x̃) ≈ 0.056–0.084.
- Table 3.3 (p.59) : λ=1 meilleur (ℓ1 0.056, pcor 0.970).
- p.61–63 : le modèle ne reproduit pas le « photon counting noise » ; Δ(y) = somme ℓ1 inter-canaux RGB (3.8) sépare réel vs synthétique (Fig 3.13).
- p.64–66 : multimétrique 14-D : séparabilité visuelle (scatter/PCA/t-SNE) - **aucun chiffre** (pas d'AUC/P_err) pour ce schéma.
- p.66 Fig 3.16 : fortes variations selon la seed → « raises concern on the reliability ».
- Table 3.4 (p.70) : classifieur supervisé x vs faux : P_err^min = 0 % en même type ; cross-type jusqu'à 1.07 %.
- Table 3.5 (p.72) : entraîné sur x̃ synthétiques (sans vrais faux) : P_err^min sur faux réels 0.36–15 % selon λ ; meilleur λ=25 : ≤ 2.5 %. **« we selected the best performing classifiers »** (p.70, p.72).
- Table 3.6 (p.74) : même config λ=1, 3 seeds : f2g 16.07 % / 0.00 % / 3.93 % → instabilité énorme.
**Limites reconnues** (p.66, p.72, p.74–75) : instabilité seed, boîte noire, pas de garanties.
**Critiques** [I]
- Sélection du « meilleur classifieur » + seuil oracle (P_err^min) → **réglage sur le test** ; résultats optimistes, l'auteur l'admet (p.72).
- [I, déduit] granularité des P_err : 0.357 % = 1/280 → **140 échantillons par classe en test**, pas 180 comme annoncé p.69 (peut-être 40 en validation). Incohérence mineure à garder en tête.
- Pas d'IC, pas de moyenne sur seeds, test sur faux **copy-machine** seulement (pas d'attaque ML dans ce chapitre).
- Faux de type "photocopie" = attaques faibles : les résultats « 0 % » ne disent rien sur les attaques ML (S3).
- Idée intéressante pour nous : entraîner un détecteur sans faux réels à partir d'un modèle de canal → mais instable avec DL ; avec un modèle BPC génératif ce serait plus contrôlé.

## Ch4 - BPC model (p.77–98) - CŒUR DU SUJET
Basé sur [67] (WIFS 2022, best paper) et [68] (journal) (p.78).
**Questions (p.80)** : adapter le BSC au canal CDP ? statistiques pertinentes ? le modèle décrit-il la réalité ?
**Modèle** [F] (p.81–85)
- Chaîne de Markov T → X → T̃ ; T_ij ~ Bern(p) i.i.d. ; X ∈ [0,1]^{kL×kL} ; T̃ binaire L×L (p.81).
- P_b(i,j|T=t) = P(T_ij ≠ T̃_ij | T=t) (4.1). BSC [25] : P_b constant = P̄b (4.2) → rejeté car (1) asymétrie noir/blanc (dot gain : les blancs flippent plus), (2) dépendance au voisinage (p.82).
- Pattern Ω_ij = voisinage h×h centré (4.3), h impair ; |Π| = 2^{h²}.
- Hypothèses : **(1) localité** P(T̃_ij|T=t) = P(T̃_ij|Ω_ij=ω_ij) (4.4) ; **(2) stationnarité** (4.5, en loi) ; **(3) indépendance a posteriori** P(T̃|T=t) = Π_ij P(T̃_ij|T=t) (4.6) (p.83).
- Estimateur : P_b(ω) = (1/L_ω) Σ_{ij: ω_ij=ω} 1{t̃_ij ≠ t_ij} (4.8, p.83) ; codebook C = {(ω, P_b(ω))} (p.85). Algorithme 1 (p.103) = simple comptage par dictionnaire.
- **PLL** (Lemme 4.3.1, 4.9–4.10, p.85) : PLL(t,y|C) = log P(T̃=t̃|T=t) = Σ_ij log π_ij, π_ij = 1−P_b(ω_ij) si t̃_ij = t_ij, P_b(ω_ij) sinon. → c'est une log-vraisemblance **sous H0 seulement** (score one-class), pas un rapport de vraisemblance.
**Données : Indigo 1×1 base** [F] (p.86–87) [43,44] ; lien public footnote 4 p.86 : `https://sipcloud.unige.ch/index.php/s/tYKffnKNRgSwBAN`.
- 1440 templates 228×228 ; HP Indigo 5500 DS (HPI55) et 7600 DS (HPI76), 812.8 dpi ; iPhone 12 Pro, Samsung Galaxy Note 20 Ultra, scanner Epson V850 Pro 2400 dpi.
- Faux = **attaque ML** : scan HR → binarisation deepnet → réimpression sur les mêmes imprimantes (p.86). f^{mm/nn} = obtenu de x_nn réimprimé sur HPImm (fn 5).
- Scanner : « 6 × 720 samples » 684×684, k=3 : x55, x76, f55/55, f76/55, f55/76, f76/76. Smartphone : « 4 × 1440 » 228×228, k=1 : x_iphone, x_samsung, f_iphone, f_samsung (HPI55 seulement). Mobile capturé **6 fois (runs)** (p.86). [?] Ambigu : 720 vs 1440 templates pour le scanner ; les 6 runs ne sont pas exploités dans Ch4–5 ?
- Prétraitement : **histogram matching** vers une CDP de référence à histogramme uniforme ; **contrôle qualité qui écarte les CDP floues** (p.87) - nombre écarté non indiqué.
**Paramètres codebook** [F] (p.87) : binarisation **Otsu** (choix délibéré : explicable, exécutable partout ; deep binarization « unpredictable ») ; scanner : vote majoritaire 3×3 par symbole ; **h = 3 → |Π| = 512**, B = 228² = 51 984, ~100 occurrences/pattern/template (fn 6 : « simplification, distribution non uniforme »).
**Résultats** [F]
- Fig 4.7 (p.90) : P_b(ω) de ~1e-3 à ~1e-1 selon le pattern ; patterns 511 (tout blanc), 255, 447 : P_b = 0 ; codebooks corrélés entre imprimantes/appareils ; iPhone < Samsung ; basse résolution → P_b plus faible (p.89).
- Fig 4.8 (p.91) : codebook des faux toujours au-dessus des originaux ; écart plus grand iPhone que Samsung ; meilleure séparabilité HPI55 + scanner (p.89).
- Fig 4.9 (p.93) / p.92 : codebook vs référence (500 paires), N_train ∈ [1,100], 30 seeds : **N=50 → ℓ1 < 1 %, ℓ∞ < 6 %** → choix N_train = 50 (critère de convergence, pas de performance d'authentification ; raisonnable). Samsung plus variable (flou/focus).
- Fig 4.10–4.11 (p.95–96) : PLL ≫ ℓ1, ℓ2, d_H, pcor sur x vs f (4 setups) **sans chiffres** ; Samsung : PLL ≈ métriques standard (p.94).
**Critiques / points ouverts** [I]
- **L'hypothèse (4.6) d'indépendance conditionnelle des flips n'est jamais testée** (ni corrélation spatiale des flips, ni sur-dispersion inter-échantillons). Physiquement douteuse : flou, focus, éclairage, encrage local varient par image → effets aléatoires communs à tous les symboles d'une image → **sur-dispersion** de la distance de Hamming par rapport au binomial. C'est testable avec très peu de données.
- La fn 6 (p.87) dit la distribution des patterns non uniforme : pour p=0.5 i.i.d., chaque fenêtre 3×3 est **exactement uniforme** sur 512 (E[L_ω] = 226²/512 ≈ 100) ; seule la variance des comptes est affectée par le chevauchement. Imprécision mineure.
- Modèle de T̃ **après binarisation Otsu** : c'est un modèle génératif de t̃ | t (on peut échantillonner t̃), **pas** de l'image en niveaux de gris x. Toute dépendance à l'algorithme de binarisation est absorbée dans le codebook.
- Sélection de qualité + histogram matching = prétraitement qui réduit la variabilité réelle (biais optimiste possible).
- Le PLL n'est pas normalisé par template : E[PLL|t] = −Σ_ij H_b(P_b(ω_ij)) dépend de la composition en patterns de t → bruit inter-template évitable (standardisation possible, idée à nous).
- Ch4 ne donne **aucun** chiffre (AUC/P_err) - uniquement histogrammes et ROC.

## Ch5 - Authentication schemes based on BPC (p.99–116)
Basé sur [67,68] et brevet [66] (p.99).
**Questions (p.100–101)** : utiliser BPC pour authentifier ? stable entre imprimantes/appareils ? le codebook par échantillon C_y est-il une statistique suffisante ? contribution de chaque pattern ?
**Schémas** [F]
- « Predictor channel » du Defender : il capture N_train objets imprimés avec un appareil standard → codebook de référence C_ref (Alg. 1, p.101–103) ; pas besoin d'enrôler chaque CDP (p.103).
- (A) **PLL** : t̃ ← Otsu(y) ; PLL(t, t̃ | C_ref) ; seuil γ « fixed on a validation set » (p.104) ; fn 1 p.104 : sans faux en validation, « fix the threshold at the lowest value of the PLL » (sur originaux). Bords : ignorer ou padding blanc (p.104).
- (B) **Masked metrics** : masque m_ij = 1{P_b(ω_ij) ≤ µ} ; d_m(t,y) = (1/M) Σ m_ij d(t_ij,y_ij) (5.1, p.104) pour ℓ1, ℓ2, d_H, pcor, PLL → M-PLL, M-d_H, etc.
**Protocole** [F] (p.107) : Indigo 1×1 base ; codebook sur **N_train = 50 originaux aléatoires** ; test sur **500 triplets (t_n, x_n, f_n)** aléatoires. Chronologie : scanner d'abord puis smartphones (p.107).
- Scanner : **µ = 0.01 « found empirically »** (p.107) ; AUC moyenné sur **10 runs** (random train/test), **sans écart-type**.
- Smartphone : P_err^min, moyenne sur les **6 runs de capture** avec randomisation train/test (p.110), **sans écart-type**.
**Résultats** [F]
- Table 5.1 (p.108) x55 scanner : PLL AUC moy. 99.94 ; ℓ2 45.57 ; pcor 90.66 ; d_H 64.45 ; masqués : M-PLL 99.99, M-ℓ2 99.98, M-d_H 99.99, M-pcor 96.67.
- Table 5.2 (p.108) x76 scanner : PLL 93.22 ; ℓ2 91.12 ; pcor 92.28 ; d_H 86.08 ; M-PLL 99.51 ; M-d_H 99.48 ; M-ℓ2 97.90 ; M-pcor 97.17. ℓ2 meilleur sur f^{55/76} (99.03) (p.107).
- **Table 5.3 (p.112) P_err^min % (µ=0.01)**, colonnes = codebook entraîné sur iPhone / Samsung :
  - iPhone test : PLL 1.88 / 2.52 ; ℓ1 20.07 ; ℓ2 22.91 ; d_H 21.15 ; pcor 17.12 ; **M-PLL 0.80 / 1.09** ; M-ℓ1 6.64/8.44 ; M-ℓ2 12.52/15.49 ; **M-d_H 0.87 / 1.07** ; M-pcor 1.99/1.93.
  - Samsung test : PLL 14.63 / 11.93 ; ℓ1 30.20 ; ℓ2 33.65 ; d_H 32.69 ; pcor 29.87 ; M-PLL 10.91 / **7.89** ; M-d_H 12.24/8.78 ; M-pcor 13.29/10.36.
  - → « from an average 20% … to a solid 1% » (p.110) ; cross-device légèrement moins bon.
- Table 5.4 (p.113) SVM RBF sur codebooks par échantillon (512 features) : N_train = N_test = 500 non chevauchants sur 1440 ; **« hyperparameters … optimized on the testing set using grid-search »** (p.113) ; 5 tirages. 1-class full 21.86 (iPhone) / 31.56 (Samsung) ; 2-class full 0.00 / 0.00 ; 1-class masked 2.30 / 17.24 ; 2-class masked 0.10 / 1.06.
- Fig 5.8 (p.115) : P_err^min vs µ → minimum autour de µ = 0.01 pour toutes les métriques (iPhone et Samsung) ; Fig 5.9 : d_H par pattern, patterns fiables séparent mieux.
**Critiques** [I]
- **Fuite / réglage sur le test** : µ « found empirically » et Fig 5.8 tracée avec P_err^min sur les données de test → µ effectivement choisi sur le test ; hyperparamètres SVM explicitement réglés sur le test (p.113) ; seuil oracle P_err^min partout. Le seuil « validation set » décrit p.104 n'est jamais utilisé dans les résultats.
- **Aucun point de fonctionnement réaliste** : jamais de P_fa à P_miss fixé (ou l'inverse, NP) avec un seuil calibré sur originaux seuls. C'est pourtant l'usage réel (le Defender n'a pas de faux, p.48, p.113).
- Pas d'écart-type ni d'IC : 500 paires → un P_err de 0.80 % correspond à ~4 erreurs par classe ; IC binomial 95 % ≈ [0.3 %, 1.9 %] → **M-PLL (0.80) vs M-d_H (0.87) vs PLL (1.88) ne sont probablement pas significativement différents** pour les deux premiers.
- Un seul type d'attaque (binarisation deepnet + réimpression sur la même imprimante) : la généralisation à des faux inconnus n'est pas testée (2-class SVM « 0.00 % » = même type de faux en train et test).
- Le codebook de référence est appris sur HPI55 seulement pour les smartphones ; pas de cross-printer en smartphone. En scanner : on teste x55 et x76 contre tous les faux, mais le codebook est-il appris par imprimante ? (pas précisé p.107) [?].
- La 2-class SVM à 0 % montre que le codebook par échantillon contient l'info, mais un détecteur entraîné sur un type de faux surapprend ce type (cf. Ch3).
- Le masquage dur (µ) jette de l'information ; l'auteur le reconnaît (p.113) → motivation du Ch6.

## Ch6 - Provable performance guarantees (p.117–136)
Basé sur [69] (WIFS 2024 best paper) (p.18).
**Questions (p.118–119)** : garanties théoriques via BPC ? que donne NP ? lien fiabilité ↔ performance ? meilleure agrégation ?
**Modèle** [F]
- T̃_ij = T_ij ⊕ δ_ij (6.2) ; D_ω = Σ_{ij:Ω_ij=ω} δ_ij (6.5) ; codebook par échantillon C_y = {P̂_b^y(ω) = D_ω/L_ω} (6.6–6.8) (p.120–123), L_ω ≈ 100 (fn 1 p.122).
- « each pattern ω gives rise to a random binomial variable D_ω **independent of each other** » (p.122). H0 : C0 = {P_b(ω)} ; H1 : C1 = {Q_b(ω)} (codebook des faux, **nécessite des faux**).
- Test de Hamming par pattern : D ~ Binom(L, P_b) sous H0, Binom(L, Q_b) sous H1 ; P_miss(γ) (6.10), P_fa(γ) (6.11), P_err^min (6.12–6.13) (p.123–124).
- Prop 6.4.1 : E[(1/L) log P] = −H(P̂_b^y; P_b) (cross-entropy) (6.16) ; Cor 6.4.1 : **PLL = −Σ_ω L_ω H(P̂_b^y(ω); P_b(ω))** (6.17) (p.124–125).
- Prop 6.4.2 : LRT par pattern ⇔ H(P̂;Q_b) − H(P̂;P_b) > log ρ / L (6.19) ; optimalité asymptotique L_ω → ∞ via Chebyshev ; E[log R/L | H0] = D_KL(P_b‖Q_b) (6.22) (p.125–126). PLL = analogue one-class ; NP = two-class (p.126).
- Prop 6.4.3 : NP ⇔ test de Hamming si P_b ≤ Q_b ; seuil critique **γ_crit = [1 + (log P_b − log Q_b)/(log(1−Q_b) − log(1−P_b))]^{-1}** (6.25) (p.126). [F] coquille : texte dit ρ=1 puis « setting ρ = 0 » (p.127) ; la vraie condition est log ρ = 0.
- Agrégation linéaire (6.26, p.127) : AD : S = Σ_ω α_ω P̂_b^y(ω) ; DA : S = Σ_ω α_ω Δ_ω (décisions binaires par pattern). Stratégies (p.127–128) : (S1) α=1 ; (S2) α = 1{P_b ≤ µ} (= masque Ch5) ; (S3) α = 1{P_err^min(ω) ≤ ν} (**requiert Q_b → faux**) ; (S4) coefficients d'une **SVM linéaire 2 classes** triés par |α|, top-k (**requiert faux**).
**Protocole** [F] (p.128) : iPhone 12 Pro seulement, 1440 triplets (t,x,f), **6 runs de capture**, histogram matching ; train 500 / test 500 triplets aléatoires ; codebooks P_b et Q_b sur le train.
**Résultats** [F]
- Fig 6.3 (p.131) : P_err^min théorique (Binom, L=100, γ_crit) vs empirique **(seuil optimal choisi sur le test)** par pattern : « closely match … especially for small P_b » (p.130). Multi-shot (6 runs fusionnés → L ×6) : gain réel mais **inférieur à la prédiction théorique** (« strongly correlated », p.130).
- « best performing patterns are those located between P_b = 1e-3 and 2e-2 » ; fiabilité ≠ discriminabilité (p.130).
- Fig 6.4 (p.132) : carte théorique P_err^min(P_b, Q_b) pour L=100 + points empiriques ; P_err = 0.5 si Q_b ≤ P_b ; « most pairs with P_b > 0.5 do not contribute » (p.130).
- Fig 6.6 (p.134) : erreur finale vs nombre k de canaux agrégés ; S2 > S3 (surprise : le critère « optimal » par pattern n'est pas optimal agrégé) ; S4 meilleur et ne se dégrade pas avec k (p.133).
- **Table 6.1 (p.135) P_err^min %** : AD single-shot S1 20.29 / S2 0.36 / S3 3.07 / S4 0.10 ; AD multi-shot 14.30 / 0.04 / 0.13 / 0.00 ; DA single 4.12 / 0.40 / 0.96 / 0.11 ; DA multi 1.20 / 0.05 / 0.06 / 0.00.
- Auteur (p.133) : S4 « requires the knowledge of both original CDP and fake CDP … we conjecture that it should be prone to errors against other types of unseen fakes [61] ».
**Critiques** [I]
- Le « k » optimal de chaque stratégie (Table 6.1) est lu sur la courbe Fig 6.6 calculée sur le test → **sélection sur le test** ; S2 single-shot 0.36 % (Ch6) vs M-d_H 0.87 % (Ch5) pour la « même » méthode : l'écart vient probablement de ce choix de k (et d'un autre split).
- Le **test LRT global** Σ_ω log R_ω (la conséquence directe de NP sous BPC + indépendance) **n'est pas évalué** : log R = Σ_ω L_ω[P̂ log(P_b/Q_b) + (1−P̂) log((1−P_b)/(1−Q_b))] est linéaire en P̂_b^y(ω) → c'est exactement une agrégation AD avec α_ω = L_ω·log[P_b(1−Q_b)/(Q_b(1−P_b))]. S4 (SVM linéaire) en est la version discriminative. → Lien direct avec le cours : **modèle génératif plug-in (type naive Bayes) vs discriminatif (régression logistique / SVM)** sur les mêmes features (Ng & Jordan 2002).
- « Garanties prouvables » = asymptotiques en L_ω → ∞, alors que L_ω ≈ 100 est fixé par la taille du template ; et conditionnelles à l'indépendance (4.6) et à la connaissance exacte de Q_b (faux connus). Ce ne sont pas des garanties contre un faux inconnu.
- La comparaison théorie/empirie (Fig 6.3) est qualitative ; l'écart en multi-shot est un **indice direct de dépendance (sur-dispersion)** que la thèse ne quantifie pas.
- Toujours pas d'IC ; P_err = 0.00–0.10 % sur 500 tests = 0–1 erreur → indiscernables statistiquement.

## Ch7 - Conclusion & future work (p.137–140) - PISTES EXPLICITES
[F]
1. Digital twin : comprendre comment les clones dévient ; cartes d'attention de gradient [86] pour les classifieurs (p.138).
2. **« the posterior independence assumption … is certainly not fully true in practice for neighbouring symbols. As such, an empirical investigation of a two-point correlation function (similar to the Ising model [87]) would certainly give more insights »** (p.138).
3. **Stationnarité** : [44] montre que l'impression est non uniforme ; étudier la variabilité de P_b pour un pattern à différentes positions fixes (p.138–139).
4. Étendre à d'autres datasets / appareils ; **« The question of cross-device performance also remains largely unexplored »** (p.139).
5. Théorie de l'agrégation linéaire ; relier les coefficients 2C-SVM à des quantités info-théoriques (p.139).
6. **Concevoir de nouveaux templates** exploitant les garanties par pattern, au lieu de la maximisation d'entropie (p.140).
[I] Les pistes 2, 3, 4 sont directement testables par nous avec les données publiques, sans imprimer quoi que ce soit ; la 5 se relie au cours (génératif vs discriminatif) ; la 6 demande une impression réelle pour être validée (hors de portée), sauf en simulation.

## Bibliographie (p.141–146) et annexe A (p.147–148) - papiers SIP liés
[F] Papiers SIP/CDP cités (avec numéro dans la thèse) :
- [42] Taran, Bonev, Voloshynovskiy, « Clonability of anti-counterfeiting printable graphical codes: a ML approach », ICASSP 2019.
- [52] Taran et al., « Adversarial detection of counterfeited printable graphical codes », ICASSP 2020.
- [43] Chaban et al., « Machine learning attack on CDP: are 1x1 patterns cloneable? », WIFS 2021 → **dataset Indigo 1×1 base**.
- [62] Taran et al., « Mobile authentication of CDP: how critical is to know fakes? », WIFS 2021 → **Indigo Mobile**.
- [46] Taran et al., « Mobile authentication of copy detection patterns », EURASIP J. Inf. Security 2023:4.
- [44] Chaban et al., « Printing variability of copy detection patterns », WIFS 2022 → **non-stationnarité de l'impression** (cité p.138).
- [61] Pulfer et al., « Authentication of CDP under ML attacks: a supervised approach », ICIP 2022.
- [63] Pulfer et al., « Anomaly localization for CDP through print estimation », WIFS 2022.
- [64] Belousov et al., « Digital twins of physical printing-imaging channel », WIFS 2022.
- [65] Belousov et al., « A ML-based digital twin for anti-counterfeiting applications with CDP », IEEE TIFS 19 (2024) 3395–3408.
- [67] Tutt et al., « Mathematical model of printing-imaging channel for blind detection of fake CDP », WIFS 2022 (best paper).
- [68] Tutt et al., « Authentication of CDP: a pattern reliability based approach », IEEE TIFS 19 (2024) 3124–3134.
- [69] Tutt & Voloshynovskiy, « Provable performance guarantees of CDP », WIFS 2024 (best paper).
- [32]/[45] Chaban et al., « Comparative analysis of CDP and PUF in authentication systems: a mobile phone perspective », EUSIPCO 2024.
- [25] Voloshynovskiy, Holotyak, Bas, « Physical object authentication: detection-theoretic comparison of natural and artificial randomness », ICASSP 2016 (modèle BSC de référence).
- [85] Beekhof, Voloshynovskiy, Farhadzadeh, « Content authentication and identification under informed attacks », WIFS 2012.
- [21] Voloshynovskiy et al., FAMOS dataset, WIFS 2012.
- Brevets : [60] EP4102399A1 (digital blueprints & physical fingerprints, 2022) ; [66] WO2024126062A1 / EP 4 386 586 A1 (reliable parts of CDP, 2024).
- Projet SNF [47] grant 182063 « Information-theoretic analysis of deep identification systems ».
Autres groupes cités : Picard (2004 [16], 2021 [48]) ; Khermaza, Tkachenko, Picard WIFS 2021 [49] ; Yadav et al. 2019 [41,51] ; Tkachenko et al. (2LQR [34], corrélations [39], rotogravure [22,23]) ; Mai Hoang thèse Lille 2014 [40] ; Chen et al. « Mixed-bit sampling graphic » SPL 2024 [35] ; Alfarozi & Pratama 2023 [53].
[I] Fait notable : la thèse ne cite **aucun** travail SIP de 2025–2026 (la plus récente = WIFS 2024, EUSIPCO 2024, arXiv SoK 2024). Le chapitre 6 est la dernière brique publiée.


# Accès aux données - tests du 2026-11-08 (faits vérifiés)
- `sipcloud.unige.ch` : **NXDOMAIN** sur le résolveur local ET sur 8.8.8.8, 1.1.1.1, 9.9.9.9 → le nom n'existe plus dans le DNS public (pas un simple timeout). `curl` → exit 6 (could not resolve host).
- Wayback Machine : dernière capture de la racine 2025-01-07 (301) ; le lien de la thèse `…/s/tYKffnKNRgSwBAN` capturé le 2024-04-29 : dossier Nextcloud **« 2023_Indigo_1x1_mobile »**, taille **9 619 533 080 octets (≈ 9.6 Go)**, téléchargement « Download all files » (zip). Les fichiers eux-mêmes ne sont pas archivés.
- `archive-ouverte.unige.ch/unige:192628` (thèse) : 200 OK. `github.com/sip-group` : 200 OK.
- [I] Conclusion : le serveur a probablement été décommissionné ou déplacé derrière le réseau UNIGE (DNS interne). Seul le labo peut fournir les données (transfert direct, SWITCHdrive, Zenodo…).

# Cartographie du cours (lectures 01–08 publiées ; semaines 9–14 à venir) - docs/schedule.md, docs/lectures/*.md
- 01 régression, pertes ; 02 GD/SGD ; 03 moindres carrés, overfitting, **max likelihood**, ridge/lasso ; 04 **généralisation, sélection de modèle, validation, K-fold CV, Hoeffding (borne sur l'erreur de test d'un f indépendant du test set ; « never tune on the test set »)**, biais–variance ; 05 classification, **classifieur de Bayes**, **régression logistique** ; 06 **SVM**, **k-NN**, malédiction de la dimension ; 07 kernels, kernel trick, NN ; 08 backprop, init, BatchNorm, **CNN**, ResNet, **data augmentation**, weight decay, dropout.
- À venir : S9 (11-10/11) Transformers, **Adversarial ML** ; S10 (11-17/18) **Ethics & fairness**, K-means, **GMM** ; S11 GMM/**EM**, matrix factorizations ; S12 text repr., LLMs ; S13 LLMs/SSL, **GANs + diffusion** (12-09, trop tard pour être central) ; S14 guest + pitch optionnel 12-16 ; **P2 due 12-17 16:00**.
- Q&A projet : labs du 2026-11-26 et 2026-12-03.

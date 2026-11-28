# Projet 2 expliqué simplement

Document de partage pour l'équipe (Elie, Gabin, Antoine), écrit le 2026-11-08.
Rendu du projet : **jeudi 2026-12-17 à 16:00**.
Version technique complète : `scoping-report.md` (même dossier).

---

## 1. Le problème de départ

Un **CDP** (copy detection pattern) est un petit carré de pixels noirs et blancs tirés au hasard, imprimé sur un emballage : boîte de médicament, parfum, etc. Le fabricant garde en secret le dessin d'origine, qu'on appelle le **template**.

L'idée repose sur un fait simple : **l'impression abîme toujours un peu le dessin**. L'encre bave, certains petits points blancs se bouchent, etc.

- Un **original** a été imprimé une fois : il est un peu abîmé.
- Un **faux** a été scanné, deviné puis réimprimé par le contrefacteur : il est abîmé deux fois, et il garde en plus les erreurs de reconstruction du contrefacteur.

**Pour vérifier un produit**, on le photographie ou on le scanne. On remet l'image en noir et blanc, puis on la compare au template. Si l'écart est trop grand, c'est un faux.

**La difficulté.** Les contrefacteurs modernes utilisent des réseaux de neurones pour deviner le dessin d'origine. Leurs faux sont si proches de l'original que le simple comptage des pixels différents ne suffit plus : on se trompe environ 20 % du temps.

## 2. Ce qu'a fait Joakim (le « modèle BPC »)

Son idée centrale : **un pixel ne s'abîme pas au hasard, ça dépend de ses voisins**.

- Un point blanc entouré de noir se bouche presque toujours.
- Un point noir au milieu du noir ne bouge jamais.

Il regarde donc chaque pixel avec ses 8 voisins, soit un petit carré 3×3. Il n'existe que 512 voisinages possibles. Pour chacun, il mesure sur quelques dizaines d'originaux la fréquence à laquelle le pixel central « se trompe ». Le résultat est une table de 512 nombres, le **codebook**. Elle dit quels endroits du dessin sont fiables et lesquels ne le sont pas.

Ensuite, pour vérifier un produit :

- une erreur à un endroit **fiable** est très suspecte ;
- une erreur à un endroit **peu fiable** est normale.

Avec cette idée, l'erreur passe d'environ 20 % à environ 1 %. C'est le résultat phare de la thèse.

## 3. Ce qui cloche, et donc notre contribution

En lisant la thèse en détail, on voit trois faiblesses.

**a) Une hypothèse jamais vérifiée.** Le modèle suppose que chaque pixel se trompe indépendamment des autres. En vrai, si une photo est un peu floue ou mal éclairée, ou si une impression est un peu plus baveuse, **toute l'image** se dégrade d'un coup. La thèse le reconnaît (p. 138) mais ne le vérifie jamais. Si l'hypothèse est fausse, les « garanties mathématiques » de la thèse sont trop optimistes.

**b) Des chiffres mesurés de façon trop favorable.** Le seuil qui sépare original et faux est choisi en regardant déjà les résultats du test. C'est comme régler sa réponse en connaissant la correction, ce que le cours interdit explicitement (lecture 04). Dans la vraie vie, le fabricant ne possède **aucun faux** quand il règle son système : il n'a que des originaux.

**c) Un seul type de contrefaçon testé.** On ne sait pas si la méthode tient face à une contrefaçon d'un type jamais vu.

**Notre projet répond à ces trois points.**

| Objectif | En clair | Ce qu'on fait |
|---|------|------------|
| **H1** | « L'hypothèse d'indépendance est-elle vraie ? » | On mesure si les erreurs varient plus que prévu d'une image ou d'une impression à l'autre. Le jeu Scantrust contient 50 dessins imprimés 50 fois chacun : c'est idéal pour ça. |
| **H2** | « Peut-on faire un meilleur score, sans avoir de faux ? » | On propose un score de détection dérivé mathématiquement du modèle de Joakim, qui tient compte de la qualité de chaque image. Il n'a besoin que d'originaux pour être réglé. |
| **H3** | « Combien de faux passent vraiment ? » | On règle le seuil uniquement avec des originaux, puis on mesure honnêtement le taux de faux acceptés, avec une marge d'incertitude. On teste aussi sur des types de faux jamais vus à l'entraînement, et on compare aux méthodes du cours (régression logistique, SVM, k-NN, petit CNN) qui, elles, ont besoin de faux pour apprendre. |

**En une phrase :** on vérifie si la méthode de Joakim tient ses promesses dans des conditions réalistes, sur des données indépendantes, et on la rend plus fiable.

## 4. Nos données : le choix est fait

- **Jeu principal : Scantrust**, public sur Kaggle (487 Mo).
  - 5000 dessins avec leurs originaux.
  - Des faux fabriqués par plusieurs méthodes de contrefaçon.
  - 50 dessins imprimés 50 fois.
- **Bonus : le jeu de la thèse (« Indigo »)**, demandé au labo. Il n'est plus téléchargeable : le serveur du labo a disparu d'Internet. S'il arrive avant le **mercredi 2026-11-25**, on l'ajoute. Sinon, tant pis : le projet est complet sans lui.

**Pourquoi Scantrust est un avantage, et pas un plan de secours :**

- **Autre imprimante** (bureau 600 dpi, au lieu d'une presse industrielle) : on teste si l'idée de Joakim marche ailleurs que sur ses propres données. La thèse demande ce test (p. 139). Un groupe concurrent (LIRIS, Lyon) affirme que non, sans l'avoir jamais mesuré.
- **Plusieurs types de faux** : on peut tester honnêtement « contrefaçon jamais vue ».
- **Impressions répétées** : c'est le test le plus direct de l'objectif H1.
- **Données publiques** : n'importe qui peut refaire nos résultats, ce qui compte dans la note (reproductibilité).

**Ce qu'on ne pourra pas faire sans Indigo**, et qu'on dira clairement dans le rapport :

- retrouver les chiffres exacts de Joakim (par exemple 0,80 %) ;
- tester le passage d'un téléphone à un autre.

On vérifiera seulement que **le même effet** apparaît sur Scantrust : les endroits fiables détectent beaucoup mieux que le simple comptage.

**Un inconvénient à connaître.** Les dessins Scantrust sont petits (52×52 pixels, contre 228×228 dans la thèse). Il y a donc moins d'information par image. On compense avec beaucoup d'images et des marges d'incertitude.

## 5. Ce qu'on va concrètement fabriquer

1. **Réimplémenter le modèle de Joakim.** Compter, pour chacun des 512 voisinages, combien de fois le pixel se trompe : quelques centaines de lignes de NumPy. On ne reprend pas le code du labo : il n'a pas de licence, il est lié à un brevet et il ne tourne pas tel quel. Il nous sert seulement de modèle à suivre.
2. **Des mesures de base** pour comparer : le simple comptage d'erreurs (notre point de départ, « baseline triviale »), puis les méthodes de la thèse.
3. **Le test de l'hypothèse (H1).**
4. **Notre nouveau score (H2).**
5. **Un réglage honnête du seuil (H3)** : avec des originaux seulement, et une garantie sur le taux de vrais produits rejetés.
6. **Les méthodes du cours qui ont besoin de faux** (logistique, SVM, k-NN, petit CNN), pour la comparaison, notamment face à des faux jamais vus.
7. **Un code propre et reproductible** : tests, graines aléatoires fixées, un script par figure.
8. **Le rapport de 4 pages**, plus la section éthique (200 à 400 mots) et l'annexe sur l'usage de l'IA.

## 6. Plan semaine par semaine

La répartition des tâches par personne sera décidée ensemble.

| Semaine | Dates | Ce qu'on fait | Fin de semaine, on doit avoir |
|--|----|----------------|------|
| **1** | lun. 11-09 → dim. 11-15 | Envoyer le mail au labo (lundi). Créer le repo, le journal d'usage de l'IA et le canevas éthique. Télécharger Scantrust (compte Kaggle) et regarder son contenu. Mettre les images en noir et blanc. Réimplémenter le modèle de Joakim (le codebook). Coder les mesures de performance. Lire l'**étape 1** de la thèse. | Premiers chiffres sur Scantrust : simple comptage contre méthode de Joakim |
| **2** | 11-16 → 11-22 | **H1** : étudier les 50 dessins imprimés 50 fois (les erreurs sont-elles indépendantes ?). Régler le seuil avec des originaux seulement. Coder les méthodes du cours (logistique, SVM, k-NN). Lire l'**étape 2**. Relancer le labo si pas de nouvelles. | Premier résultat H1 ; premières mesures honnêtes |
| **3** | 11-23 → 11-29 | **H2** : notre nouveau score. **H3** : test sur les faux jamais vus. Commencer le squelette du rapport LaTeX et les premières figures. **Mercredi 11-25 : dernier jour pour intégrer Indigo.** Q&A du jeudi 11-26 si utile. Lire l'**étape 3**. | Tous les résultats principaux, en version 1 |
| **4** | 11-30 → 12-06 | Vérifier la solidité des résultats : nombre d'originaux nécessaires, réglages, marges d'incertitude. Petit CNN, en temps limité. Mail de résultats au labo (mer. 12-02). Q&A du jeudi 12-03 si utile. | **Dimanche 12-06 : on arrête les expériences** |
| **5** | 12-07 → 12-13 | Rédaction. Section éthique et annexe IA. Brouillon complet le jeudi 12-10. Relecture croisée, puis par une personne extérieure. Vérifier que le code tourne depuis zéro sur une autre machine. | Rapport presque final, code vérifié |
| **6** | 12-14 → 12-17 | Dernières corrections. **Soumission le mardi 12-15 au soir**, pour garder une marge. | Rendu avant jeudi 12-17, 16:00 |

Rituels proposés : un point d'équipe d'une heure le dimanche soir, et chacun note au fil de l'eau son usage de l'IA (obligatoire pour l'annexe).

## 7. Ce qu'il faut lire dans la thèse

Fichier : `ML-2026-Project2/references/Tutt_2025_PhD_thesis_CDP.pdf`.
**Attention aux numéros de page** : on utilise le numéro imprimé en haut de page. Dans le lecteur PDF, il faut ajouter 27 (la p. 77 de la thèse est la page 104 du PDF).

On lit en trois étapes, de la plus simple à la plus technique. Pas besoin de tout comprendre du premier coup : l'idée est d'y revenir.

### Étape 1 (semaine 1, environ 2 h) : comprendre le principe

| Pages (PDF) | Contenu | Ce qu'il faut retenir |
|----|-----|----------|
| p. 10–15 (PDF 37–42) | Ce qu'est un CDP, les trois acteurs (fabricant, contrefacteur, vérificateur), les types de contrefaçon | Figures 1.5, 1.6 et 1.7. Pourquoi les faux par réseau de neurones sont dangereux (p. 14). |
| p. 77–85 (PDF 104–112) | Le modèle de Joakim | Pourquoi le voisinage compte (Fig 4.1 à 4.3). Les trois hypothèses (p. 83), surtout la **troisième**, l'indépendance. Le codebook (p. 83–85). |
| p. 86–89 (PDF 113–116) | Ses données et ses réglages | Comment le dessin est remis en noir et blanc (méthode d'Otsu). Pourquoi des carrés 3×3. Les images floues écartées (p. 87). |

### Étape 2 (semaine 2, environ 2 h) : les méthodes et les résultats

| Pages (PDF) | Contenu | Ce qu'il faut retenir |
|----|-----|----------|
| p. 28–32 (PDF 55–59) | Le vocabulaire des tests | **P_miss** (rejeter un vrai produit), **P_fa** (accepter un faux), la courbe ROC, et l'« erreur moyenne minimale » utilisée partout dans la thèse. |
| p. 99–106 (PDF 126–133) | Les méthodes de vérification de Joakim | Le score PLL (p. 103–104) et le **masque** qui ne garde que les endroits fiables (p. 104–106). |
| p. 107–116 (PDF 134–143) | Ses résultats | **Table 5.3 (p. 112)** : ~20 % d'erreur avec le simple comptage, ~1 % avec le masque (iPhone). Remarquer que les réglages sont choisis en regardant le test (p. 107 et p. 113). |

### Étape 3 (semaine 3, environ 2 h) : les « garanties » et les pistes ouvertes

| Pages (PDF) | Contenu | Ce qu'il faut retenir |
|----|-----|----------|
| p. 120–127 (PDF 147–154) | Les garanties mathématiques | L'idée générale suffit : sous l'hypothèse d'indépendance, on peut calculer à l'avance le taux d'erreur. C'est exactement ce qu'on va tester. |
| p. 128–135 (PDF 155–162) | Les expériences du chapitre 6 | **Fig 6.3 (p. 131)** : avec plusieurs photos, la réalité est moins bonne que la théorie, premier indice que l'indépendance ne tient pas. **Table 6.1 (p. 135).** |
| p. 137–140 (PDF 164–167) | Conclusion et travaux futurs | Les pistes que Joakim propose lui-même (p. 138–139). Notre projet en reprend trois : indépendance, autres données, généralisation. |

### Optionnel

- **p. 37–48 et 69–75 (PDF 64–75 et 96–102)**, chapitre 3, pour la personne qui fera le petit CNN : on y voit un réseau de neurones qui marche très bien ou très mal selon le hasard de l'entraînement (Table 3.6, p. 74).
- **Dataset Scantrust** : la page Kaggle (« Copy Detection Pattern Dataset », par Scantrust) et le papier Khermaza, Tkachenko, Picard, WIFS 2021.

### Cours à revoir (dans cet ordre d'utilité)

| Cours | Pourquoi |
|---|-----------|
| 04a | Validation, et « ne jamais régler sur le test » : le cœur de H3 |
| 03c | Maximum de vraisemblance : le codebook en est un |
| 05b | Régression logistique : baseline supervisée |
| 06a / 06b | SVM et k-NN : baselines |
| 08b | CNN : baseline optionnelle |
| Cours du 2026-11-17 | Éthique : pour la section éthique |

## 8. Petit lexique

- **Template** : le dessin secret d'origine (noir et blanc).
- **Original / faux** : un produit authentique imprimé une fois / une copie fabriquée par un contrefacteur.
- **Binariser** : remettre une photo en noir et blanc pur pour la comparer au template.
- **Flip** : un pixel dont la couleur après impression et photo n'est plus celle du template.
- **Voisinage (pattern)** : le pixel et ses 8 voisins, soit un carré 3×3 ; il y en a 512 sortes.
- **Codebook** : la table qui donne, pour chaque voisinage, la probabilité de flip chez les originaux.
- **Score** : un nombre calculé pour chaque produit ; plus il est grand, plus le produit est suspect.
- **Seuil** : la valeur du score au-dessus de laquelle on déclare « faux ».
- **P_miss** : la proportion de vrais produits rejetés à tort.
- **P_fa** : la proportion de faux acceptés à tort. C'est le plus grave (pensez aux médicaments).
- **Calibration** : vérifier qu'un seuil réglé pour rejeter 1 % des vrais produits en rejette bien environ 1 %.
- **Sur-dispersion** : quand les erreurs varient plus d'une image à l'autre que ce que le modèle prévoit. C'est le signe que l'hypothèse d'indépendance est fausse.
- **Attaque non vue** : une méthode de contrefaçon absente des données utilisées pour régler le système.
- **Baseline** : la méthode de référence, simple, à laquelle on compare la nôtre.

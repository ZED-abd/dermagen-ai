# DermaGen AI · Analyse des résultats

[Issue #5](https://github.com/ZED-abd/dermagen-ai/issues/5)

## Provenance et protocole

DermaGen AI compare sept scénarios de classification sur DermaMNIST+ RGB à 64 × 64 pixels. La campagne conserve les partitions officielles de 7 007 images pour Train, 1 003 pour Validation et 2 005 pour Test. Les tableaux archivés du notebook expérimental, section 10, ont été transcrits dans le CSV public pour une seule graine, 42. Validation sert aux choix avant gel. Les scores Test proviennent de l’évaluation sur les checkpoints gelés. [CSV historique complet](https://github.com/ZED-abd/dermagen-ai/blob/d4e125e6a6e6ecd355fc97119f648863a22b78c8/results/historical_metrics_full.csv) · [Note de provenance](https://github.com/ZED-abd/dermagen-ai/blob/d4e125e6a6e6ecd355fc97119f648863a22b78c8/results/historical_metrics_provenance.md)

La note de provenance indique 12 époques pour les CNN, avec le même nombre de mises à jour, et 15 époques pour les générateurs. Les quotas calculés sur Train sont de 131 images supplémentaires pour `akiec`, 279 pour `df` et 260 pour `vasc`, soit 670 par générateur et autant de répétitions pour le sur-échantillonnage. En TSTR (*Train on Synthetic, Test on Real*), le CNN apprend uniquement sur des images synthétiques, à raison de 256 par classe, et s’évalue sur les partitions réelles. La décision de classification utilise l’argmax.

## Accuracy, F1 macro et Balanced Accuracy

L’accuracy mesure la proportion globale de prédictions correctes. Le F1 macro moyenne les F1 des sept classes et leur donne le même poids. La Balanced Accuracy moyenne les rappels des classes présentes dans la partition. Les scores et les rappels sont exprimés en pourcentage. L’écart de F1 en points vaut 100 × (F1 du scénario − F1 du CNN réel de la même partition). L’écart relatif divise cette différence par le F1 de référence puis la multiplie par 100. Les calculs utilisent la précision du CSV avant arrondi.

### Validation — graine 42

| Scénario | Accuracy (%) | F1 macro (%) | Balanced Accuracy (%) | Écart F1 (points) | Écart F1 relatif (%) |
| --- | ---: | ---: | ---: | ---: | ---: |
| CNN réel seul | 68,49 | 23,46 | 21,27 | Référence | Référence |
| Augmentation classique | 67,90 | 18,17 | 17,88 | −5,29 | −22,56 |
| Sur-échantillonnage | 68,59 | 28,08 | 25,16 | +4,61 | +19,66 |
| Réel + CVAE | 67,50 | 27,25 | 25,66 | +3,79 | +16,14 |
| Réel + cGAN | 67,40 | 19,03 | 18,62 | −4,43 | −18,88 |
| TSTR CVAE | 40,98 | 19,19 | 27,59 | −4,28 | −18,22 |
| TSTR cGAN | 50,65 | 21,58 | 26,69 | −1,88 | −8,01 |

### Test figé — graine 42

| Scénario | Accuracy (%) | F1 macro (%) | Balanced Accuracy (%) | Écart F1 (points) | Écart F1 relatif (%) |
| --- | ---: | ---: | ---: | ---: | ---: |
| CNN réel seul | 68,93 | 23,34 | 21,45 | Référence | Référence |
| Augmentation classique | 67,88 | 16,89 | 17,27 | −6,45 | −27,62 |
| Sur-échantillonnage | 68,28 | 28,64 | 26,32 | +5,29 | +22,68 |
| Réel + CVAE | 68,23 | 29,08 | 28,33 | +5,74 | +24,59 |
| Réel + cGAN | 67,48 | 16,68 | 17,23 | −6,66 | −28,55 |
| TSTR CVAE | 41,70 | 19,53 | 27,40 | −3,81 | −16,34 |
| TSTR cGAN | 49,93 | 21,63 | 25,91 | −1,71 | −7,34 |

## Rappel des classes visées par les quotas

Le rappel rapporte les bonnes prédictions au nombre d’images réelles de la classe. Le CSV publie les rappels des sept classes. Le tableau ci-dessous reprend les trois catégories auxquelles la campagne a ajouté des exemples ou appliqué le sur-échantillonnage.

### Validation — rappels en pourcentage

| Scénario | akiec | df | vasc |
| --- | ---: | ---: | ---: |
| CNN réel seul | 12,12 | 0,00 | 7,14 |
| Augmentation classique | 0,00 | 0,00 | 7,14 |
| Sur-échantillonnage | 21,21 | 0,00 | 28,57 |
| Réel + CVAE | 12,12 | 0,00 | 42,86 |
| Réel + cGAN | 0,00 | 0,00 | 14,29 |
| TSTR CVAE | 0,00 | 0,00 | 21,43 |
| TSTR cGAN | 30,30 | 25,00 | 0,00 |

### Test figé — rappels en pourcentage

| Scénario | akiec | df | vasc |
| --- | ---: | ---: | ---: |
| CNN réel seul | 13,64 | 0,00 | 3,45 |
| Augmentation classique | 0,00 | 0,00 | 0,00 |
| Sur-échantillonnage | 13,64 | 4,35 | 41,38 |
| Réel + CVAE | 13,64 | 13,04 | 48,28 |
| Réel + cGAN | 0,00 | 0,00 | 3,45 |
| TSTR CVAE | 0,00 | 4,35 | 24,14 |
| TSTR cGAN | 24,24 | 26,09 | 10,34 |

## Interprétation

- **CNN seul.** Sur Test, l’accuracy atteint 68,93 %, alors que la Balanced Accuracy vaut 21,45 %. Le rappel de `nv`, classe majoritaire, atteint 96,94 %. Les rappels de `df` et de `vasc` valent respectivement 0,00 % et 3,45 %.
- **Augmentation classique.** Le F1 macro est inférieur à celui du CNN réel sur Validation et sur Test. Sur Test, les trois classes ciblées ont un rappel nul dans ce scénario.
- **Sur-échantillonnage et CVAE.** Sur Validation, le sur-échantillonnage devance le CVAE de 0,83 point de F1 macro. Sur Test, le CVAE devance le sur-échantillonnage de 0,45 point (+1,56 % en relatif). Face au CNN réel, le CVAE porte le rappel Test de `df` de 0,00 % à 13,04 % et celui de `vasc` de 3,45 % à 48,28 %. Le rappel de `akiec` reste à 13,64 %.
- **cGAN ajouté à Train.** Le F1 macro Test recule de 6,66 points par rapport au CNN réel. Le rappel `akiec` tombe de 13,64 % à 0,00 %, tandis que celui de `vasc` reste à 3,45 %.
- **TSTR.** Sur Test, les deux variantes synthétiques seules ont une Balanced Accuracy supérieure à la référence et un F1 macro inférieur. Par exemple, le TSTR CVAE atteint 62,33 % de rappel pour `mel` et 46,61 % pour `nv`, contre 18,39 % et 96,94 % avec le CNN réel. Les scores agrégés reflètent ainsi des profils d’erreurs différents.

## Matrices de confusion, figures et limites

Le dépôt publie les rappels et les scores agrégés. La répartition des erreurs entre paires de classes nécessite les matrices de confusion ou les prédictions d’origine. Les matrices et figures n’étaient pas disponibles lors de l’analyse initiale. Elles sont désormais fournies dans les [matrices historiques](confusion_matrices/) et [figures](figures/), avec leur [provenance](historical_figures_provenance.md). Elles permettent d’examiner les confusions entre classes sans rouvrir Test.

Une seule graine figure dans les tableaux. L’inversion de l’ordre CVAE/sur-échantillonnage entre Validation et Test et le faible écart sur Test invitent à limiter l’interprétation à ces mesures. La dispersion entre entraînements et la stabilité des écarts restent inconnues.

> **Mise à jour technique du 26 décembre 2026 (assistance IA) :** les matrices originales Validation et Test figé ainsi que les courbes historiques ont été récupérées depuis les artefacts privés de la campagne. Voir [provenance et contrôles](historical_figures_provenance.md), [matrices](confusion_matrices/) et [figures](figures/). Ce complément n'est pas une nouvelle évaluation et ne modifie pas l'interprétation scientifique d'Ismail.

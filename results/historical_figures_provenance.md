# Figures historiques et matrices de confusion

Relecture du 26 décembre 2026. Les fichiers de ce dossier sont des agrégats tirés des résultats archivés de la campagne du 19 décembre 2026 (graine 42), **sans aucun entraînement ni nouvelle évaluation Test**. Aucun modèle, poids, fichier d'images cliniques, exemple synthétique, indice de voisin ou lien privé n'est inclus.

## Matrices de confusion

Les 14 CSV de `confusion_matrices/` sont copiés à l'identique depuis l'archive originale de validation et poids, en conservant l'ordre des classes `akiec,bcc,bkl,df,mel,nv,vasc`. Les lignes sont les classes réelles et les colonnes sont les prédictions. Les images PNG `figures/confusion_{validation,test}_original.png` proviennent directement de la même archive; elles ne sont pas reconstruites.

Correspondance des fichiers originaux `campagne/Validation_matrice_N.csv` et `campagne/Test_final_matrice_N.csv` :

| N | Scénario | Nom publié |
|---:|---|---|
| 0 | Réel seul | real_only |
| 1 | Augmentation classique | classic_augmentation |
| 2 | Sur-échantillonnage | oversampling |
| 3 | Réel + CVAE | real_plus_cvae |
| 4 | TSTR CVAE | tstr_cvae |
| 5 | Réel + cGAN | real_plus_cgan |
| 6 | TSTR cGAN | tstr_cgan |

Chaque matrice est de forme 7 × 7, à valeurs entières positives ou nulles. Les totaux des lignes sont respectivement (33,52,110,12,111,671,14) en Validation (1 003) et (66,103,220,23,223,1341,29) en Test (2 005). Tous les rappels, l'accuracy, le F1 macro et la Balanced Accuracy recalculés **à partir des comptes déjà archivés** concordent avec [le tableau historique](historical_metrics_full.csv) à 0,5 millionième près. Les comptes ne sont pas reconstruits depuis les rappels.

Deux CSV et un PNG du CNN de référence et de la classe majoritaire sont également conservés dans `reference_validation_*` et `confusion_reference_validation_original.png`, depuis le répertoire `reference/` de l'archive. La matrice CNN de référence est identique à celle du scénario Réel seul de la campagne.

## Courbes d'apprentissage

Les 10 journaux complets sous `learning_curves/` sont copiés à l'identique depuis les fichiers `historique.csv` historiques de l'archive : AE, VAE, CVAE et cGAN sur 15 époques ; les six CNN comparatifs sur 12 époques chacun. Les historiques Keras indexent les époques à partir de 0 ; le journal cGAN à partir de 1.

Les quatre PNG originaux des générateurs sont des sorties déjà enregistrées dans le notebook expérimental : AE cellule 21 sortie 2, VAE cellule 24 sortie 2, CVAE cellule 26 sortie 2, cGAN cellule 29 sortie 1 (indices commençant à zéro). Seules les sorties de graphiques de pertes sont reprises, et non les reconstructions/images générées.

Le CSV complet du CNN réel seul n'a pas été retrouvé dans l'archive. La courbe originale complète est conservée telle quelle (`learning_cnn_reference_original.png`, cellule 15 sortie 3). Les trois dernières époques (indices 9–11) sont les seules valeurs tabulaires conservées dans le notebook (cellule 15 sortie 2, précision d'affichage six décimales) et sont transcrites dans `cnn_reference_last_three_epochs.csv`. Aucune donnée intermédiaire n'a été inventée ou extraite approximativement du graphique.

La figure `learning_cnn_comparison_from_csv.png` est un nouveau **tracé** des six journaux complets, avec les trois valeurs disponibles de la référence représentées en pointillés, sans réexécuter les modèles. Ce n'est pas un nouvel entraînement. Les mesures sont issues d'une seule graine et ne permettent pas d'établir un avantage robuste ; les pertes des générateurs ne valident pas la qualité clinique des images.

## Contrôle reproductible

Depuis la racine du dépôt :
```bash
python results/verify_historical_figures.py
python results/verify_historical_figures.py --render  # matplotlib requis
```
Le premier contrôle ne requiert que la bibliothèque standard Python. Il vérifie les 14 matrices historiques contre les 140 valeurs agrégées (10 métriques par scénario et partition), les matrices de référence et les époques/valeurs finies des journaux. Le second retrace uniquement le graphique comparatif. Les PNG originaux sont conservés séparément et ne sont pas écrasés.

# Sources et artefacts

## Références publiques

- [MedMNIST : jeu de données et documentation](https://medmnist.com/). Sous-ensemble DermaMNIST+ en RGB, résolution 64 × 64, partitions officielles. Consulter les conditions de réutilisation en amont de toute redistribution.
- [Dépôt de référence MedMNIST](https://github.com/MedMNIST/MedMNIST). À utiliser pour vérifier les noms de classes et l’interface de chargement.

## Inventaire interne à l’équipe

| Élément | État | Destination publique prévue |
| --- | --- | --- |
| Notebook expérimental DermaGen-AI.ipynb | Conservé séparément | Export sans sorties ni métadonnées privées dans notebooks/ |
| Split, préparation et CNN de référence | Dans le notebook expérimental | Code vérifié au jalon données/baseline |
| AE, VAE, CVAE et cGAN | Dans le notebook expérimental | Code modularisé aux jalons suivants |
| Mesures et matrices agrégées | Issues de la campagne existante | Documentation après vérification à la source |
| Données originales, images, poids et archives | Hors Git | Non publiés dans ce dépôt |

## Contrôles avant publication

1. Assainir le Markdown et le code : pas de lien privé, d’identifiant, de secret ni de chemin personnel.
2. Nettoyer toutes les sorties du notebook, y compris les grilles d’images et les archives encodées. Vérifier l’absence d’images cliniques, de données brutes et de checkpoints dans les fichiers suivis.
3. Séparer les tests structurels des entraînements. Conserver les résultats existants et ne pas retravailler la configuration avec les scores du Test.
4. Documenter chaque métrique publiée avec son scénario, sa partition et ses limites ; ne pas présenter une mesure sur une seule graine comme une validation clinique.

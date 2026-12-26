# Fiche modèle — GAN conditionnel (cGAN)

DermaGen AI · 23 décembre 2026 · [Version examinée](https://github.com/ZED-abd/dermagen-ai/tree/053ec6a75bf2fea0ba679f38c64420b73256c5ba)

## Objectif

Le cGAN génère des images de lésions cutanées à partir d’un bruit aléatoire et d’une classe choisie. DermaGen AI étudie si l’ajout de ces images à l’entraînement aide le CNN à reconnaître les classes minoritaires de [DermaMNIST+](dataset_card.md).

## Architecture et conditionnement

Dans [generative.py](../dermagen/generative.py), `build_cgan(seed=42)` renvoie le générateur, le discriminateur et la fonction de mise à jour. Les deux réseaux reçoivent une classe codée en one-hot sur sept positions, dans l’ordre défini par [data.py](../dermagen/data.py) (`akiec`, `bcc`, `bkl`, `df`, `mel`, `nv`, `vasc`).

### Générateur

| Étape | Opération | Sortie hors lot |
| --- | --- | --- |
| Entrée | Concaténation du bruit normal standard de dimension 32 et de la classe | 39 |
| Projection | Couche dense de 4 096 unités, ReLU et remise en forme | 8 × 8 × 64 |
| Agrandissement 1 | Convolution transposée, 64 filtres | 16 × 16 × 64 |
| Agrandissement 2 | Convolution transposée, 32 filtres | 32 × 32 × 32 |
| Agrandissement 3 | Convolution transposée, 16 filtres | 64 × 64 × 16 |
| Image | Convolution 3 × 3, 3 filtres, sigmoïde | 64 × 64 × 3 |

Chaque convolution transposée utilise un noyau 4 × 4, un pas de 2, un remplissage `same` et une activation ReLU. La sortie RGB est comprise entre 0 et 1.

### Discriminateur

Une couche dense transforme la classe en une carte de 64 × 64 pixels. La concaténation avec l’image RGB donne quatre canaux. Trois convolutions 4 × 4 de pas 2 avec remplissage `same` utilisent successivement 16, 32 et 64 filtres. Chacune est suivie d’une LeakyReLU de pente négative 0,2. Après aplatissement du tenseur 8 × 8 × 64, une couche dense produit un score brut (logit) pour la paire image-classe.

## Entraînement adversarial

Pour chaque mini-lot, `update_gan` convertit les indices de classe en vecteurs one-hot et effectue deux mises à jour.

1. **Discriminateur.** Le générateur produit des images pour les classes du lot. Le calcul bloque le gradient vers le générateur. La perte du discriminateur est la moyenne des entropies croisées binaires sur les images réelles (cible 1) et synthétiques (cible 0).
2. **Générateur.** Un nouveau tirage de bruit conserve les mêmes classes. Le générateur minimise l’entropie croisée binaire avec la cible 1 pour les images produites. Seuls ses paramètres sont mis à jour à cette étape.

Les deux pertes utilisent `BinaryCrossentropy(from_logits=True)`. Chaque réseau possède son propre optimiseur Adam avec un taux d’apprentissage de 0,0002 et un coefficient β₁ de 0,5. La graine par défaut est 42. La taille des lots d’entraînement, le nombre d’époques et les quotas historiques ne sont pas documentés dans la version examinée.

## Génération et évaluation

Le [protocole du projet](../README.md) réserve Train à l’apprentissage et à la définition des quotas, Validation aux choix expérimentaux et Test à l’évaluation finale après gel des paramètres et des modèles. Les partitions Validation et Test restent composées d’images réelles.

Dans [evaluation.py](../dermagen/evaluation.py), `generate_conditioned` utilise par défaut une graine de 42 et des lots de **64 pour la génération**. La comparaison avec le CVAE prévoit les mêmes quotas par classe. La fonction `augment_training` ajoute ensuite les images synthétiques et leurs étiquettes aux données réelles d’entraînement.

## Résultats disponibles

Le [tableau historique](../results/historical_metrics.csv) rapporte les scores du classifieur sur le Test réel pour la graine 42.

| Données d’entraînement du CNN | F1 macro |
| --- | ---: |
| Images réelles seules | 0,2334 |
| Images réelles et images du cGAN | 0,1668 |

Sur cette campagne, le F1 macro baisse de **0,0666** avec l’ajout des images du cGAN. Une seule graine ne permet pas d’établir la robustesse de cet écart. Le tableau ne donne ni le rappel par classe ni une mesure directe de la diversité des images.

Le [test technique](../tests/test_generative.py) vérifie sur des entrées factices que les pertes sont finies, que les poids des deux réseaux changent et que les sept conditions produisent des sorties au format attendu. L’équipe a [signalé la réussite des tests](https://github.com/ZED-abd/dermagen-ai/issues/4#issuecomment-7946022812). Ces contrôles ne mesurent pas la fidélité des images à la classe demandée.

## Limites et usages exclus

- Le générateur peut produire des images très proches malgré des bruits différents, phénomène appelé effondrement des modes. Aucune mesure publiée ne permet de l’attribuer à cette campagne.
- Les classes rares offrent peu d’exemples réels. La mémorisation et la reproduction de biais restent possibles.
- La conformité à la classe demandée reste à évaluer. Le score du CNN seul ne permet pas d’expliquer la baisse observée.
- Le projet est pédagogique. Les images générées ne doivent servir ni au diagnostic ni à une décision clinique.

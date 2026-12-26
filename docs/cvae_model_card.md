# Fiche modèle — Conditional Variational Autoencoder (CVAE)

**Projet :** DermaGen AI — EMSI Rabat, 5e année Data Science & IA
**Date de préparation :** 22 décembre 2026

## 1. Objectif

Le CVAE est un modèle génératif qui apprend à reconstruire des images en tenant compte de leur classe. Il permet ensuite de produire des images synthétiques à partir d'un vecteur latent et d'une classe demandée.

Dans DermaGen AI, son objectif est d'étudier la possibilité d'enrichir les données d'entraînement des classes minoritaires de DermaMNIST+. Un gain de classification n'est pas démontré par le seul fonctionnement du modèle.

## 2. Implémentation de référence

Le modèle public est construit avec TensorFlow/Keras, via la fonction `build_vae(conditional=True, seed=42)` de `dermagen/generative.py`. Cette fonction renvoie le CVAE et son décodeur. Elle n'effectue aucun entraînement à elle seule.

- Source : [generative.py](https://github.com/ZED-abd/dermagen-ai/blob/f888f381c473d0b17bdf03e0c8bcaf4cc9c4705b/dermagen/generative.py).
- Version vérifiée : `f888f381c473d0b17bdf03e0c8bcaf4cc9c4705b`.
- Entrée image : 64 × 64 × 3, pixels normalisés dans [0,1].
- Entrée condition : vecteur one-hot de taille 7.
- Sortie : image RGB de 64 × 64 pixels dans [0,1].

## 3. Encodeur

| Couche / opération | Dimensions de sortie (hors batch) | Activation |
| --- | --- | --- |
| Image d'entrée | 64 × 64 × 3 | — |
| Conv2D, 16 filtres, noyau 3, stride 2, same | 32 × 32 × 16 | ReLU |
| Conv2D, 32 filtres, noyau 3, stride 2, same | 16 × 16 × 32 | ReLU |
| Conv2D, 64 filtres, noyau 3, stride 2, same | 8 × 8 × 64 | ReLU |
| Flatten | 4 096 | — |
| Concaténation avec la classe | 4 103 | — |
| Dense moyenne (mu) | 32 | Linéaire |
| Dense log-variance | 32 | Linéaire |
| Échantillonnage | 32 | — |

Les deux couches Dense sont des branches parallèles. Le modèle utilise la reparamétrisation : z = mu + exp(0,5 × log-variance) × epsilon, avec epsilon tiré d'une loi normale standard. Dans la couche d'échantillonnage, la log-variance est limitée à l'intervalle [-10,10].

## 4. Décodeur

| Couche / opération | Dimensions de sortie (hors batch) | Activation |
| --- | --- | --- |
| Concaténation de z et de la classe | 39 | — |
| Dense | 4 096 | ReLU |
| Reshape | 8 × 8 × 64 | — |
| Conv2DTranspose, 64 filtres, noyau 4, stride 2, same | 16 × 16 × 64 | ReLU |
| Conv2DTranspose, 32 filtres, noyau 4, stride 2, same | 32 × 32 × 32 | ReLU |
| Conv2DTranspose, 16 filtres, noyau 4, stride 2, same | 64 × 64 × 16 | ReLU |
| Conv2D, 3 filtres, noyau 3, same | 64 × 64 × 3 | Sigmoïde |

Le décodeur peut être utilisé séparément pour produire des images à partir d'un vecteur latent de dimension 32 et d'une classe choisie.

## 5. Conditionnement par classe

Le vecteur one-hot possède sept composantes et respecte l'ordre : akiec, bcc, bkl, df, mel, nv, vasc. Il est ajouté aux caractéristiques de l'encodeur, puis de nouveau au vecteur latent à l'entrée du décodeur. Cela permet de conditionner la reconstruction et la génération sur la classe demandée, sans garantir que les images produites possèdent effectivement les caractéristiques médicales correspondantes.

## 6. Fonction de perte et hyperparamètres

La perte totale combine une erreur de reconstruction MSE et un terme de régularisation KL pondéré :

```text
Loss = MSE(image, reconstruction) + 0.001 × KL
KL = -0.5 × moyenne(1 + log_var - mu² - exp(log_var))
```

La moyenne du terme KL est calculée sur les éléments du tenseur après limitation de la log-variance, conformément à l'implémentation. Elle rapproche les distributions latentes d'une loi normale standard.

| Paramètre | Valeur vérifiée dans le code |
| --- | --- |
| Dimension latente | 32 |
| Nombre de classes | 7 |
| Optimiseur | Adam (configuration par défaut de Keras) |
| Coefficient KL | 0,001 |
| Perte de reconstruction | MSE |
| Graine par défaut | 42 |
| Learning rate explicite | Non renseigné dans le constructeur |
| Taille du batch d'entraînement complet | Non vérifiée |
| Nombre d'époques et early stopping | Non vérifiés |

Le README recommande Python 3.12 et TensorFlow CPU 2.20.0 pour les tests. Cette configuration ne constitue pas une preuve des hyperparamètres de l'expérience historique.

## 7. Données et protocole

Le projet prévoit l'entraînement du CVAE sur Train uniquement (7 007 images). Validation sert aux choix et le Test réel reste réservé à l'évaluation finale après gel. Le module de données normalise les images dans [0,1]. Les conditions sont représentées sous forme one-hot avant d'être transmises au CVAE.

Les quotas de génération, la méthode de sélection des images synthétiques, les paramètres d'entraînement historique et les checkpoints n'ont pas été vérifiés.

## 8. Résultats disponibles

Le fichier [tests/test_generative.py](https://github.com/ZED-abd/dermagen-ai/blob/f888f381c473d0b17bdf03e0c8bcaf4cc9c4705b/tests/test_generative.py) définit un test du CVAE sur deux entrées factices. Il vérifie :

- La forme des sorties, les valeurs finies et l'intervalle [0,1].
- Une mise à jour sur un mini-lot avec une perte finie.
- La génération de sept images, une par condition, à partir de codes latents nuls.
- La conservation des sorties du décodeur après sauvegarde et rechargement du modèle.

Le commentaire du responsable technique daté du 22 décembre dans l'[issue #4](https://github.com/ZED-abd/dermagen-ai/issues/4#issuecomment-7946022812) annonce 8 tests réussis sur 8 pour l'ensemble des modules, dont le test de sérialisation CVAE. Ces vérifications sont rapportées par l'équipe, non réexécutées ici. Elles ne correspondent pas à une mesure de qualité de génération.

Aucun score de classification, F1 macro, rappel par classe, métrique de reconstruction sur données réelles ou mesure de diversité n'a été trouvé dans les fichiers publics examinés ni dans l'issue #1. Le notebook expérimental et ses sorties sont conservés séparément. Les résultats historiques restent donc non vérifiés.

## 9. Limites et usages exclus

- Risque de reconstruction trop lissée et de perte de détails dermatologiques.
- Déséquilibre du corpus : les classes rares peuvent rester difficiles à apprendre.
- Risque de mémorisation d'images et de manque de diversité ; ces risques n'ont pas été évalués dans les résultats accessibles.
- Le conditionnement ne garantit pas la validité de la classe générée.
- Le bénéfice de l'augmentation synthétique doit être comparé aux alternatives sur un protocole identique, sans ajustement à partir du Test.
- Une seule graine ne suffit pas pour démontrer la robustesse.
- Usage pédagogique uniquement, sans utilisation pour un diagnostic ou une décision clinique.

## 10. Références

- [Code des modèles](https://github.com/ZED-abd/dermagen-ai/blob/f888f381c473d0b17bdf03e0c8bcaf4cc9c4705b/dermagen/generative.py)
- [Module des données](https://github.com/ZED-abd/dermagen-ai/blob/f888f381c473d0b17bdf03e0c8bcaf4cc9c4705b/dermagen/data.py)
- [README du dépôt](https://github.com/ZED-abd/dermagen-ai/blob/f888f381c473d0b17bdf03e0c8bcaf4cc9c4705b/README.md)
- [Suivi technique #4](https://github.com/ZED-abd/dermagen-ai/issues/4)
- [Issue #1 — résultats et intégration](https://github.com/ZED-abd/dermagen-ai/issues/1)

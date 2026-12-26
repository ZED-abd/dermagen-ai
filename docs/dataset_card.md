# Fiche dataset — DermaMNIST+

**Projet :** DermaGen AI — EMSI Rabat, 5e année Data Science & IA
**Date de préparation :** 22 décembre 2026

## 1. Présentation et provenance

DermaMNIST+ est un sous-ensemble de la collection MedMNIST+ (version 3.0, publiée le 16 janvier 2024). Il s'appuie sur HAM10000, une collection de 10 015 images dermatoscopiques de lésions cutanées provenant principalement de deux centres en Autriche et en Australie.

Dans DermaGen AI, la résolution retenue est de 64 × 64 pixels en couleur RGB (3 canaux). Le fichier attendu est `dermamnist_64.npz`, disponible dans la distribution officielle [Zenodo](https://zenodo.org/records/10519652). La somme MD5 indiquée par le [code officiel MedMNIST](https://github.com/MedMNIST/MedMNIST/blob/main/medmnist/info.py) pour cette archive est `b70a2f5635c6199aeaa28c31d7202e1f`. Elle n'a pas été recalculée localement : le fichier réel n'a pas été téléchargé ici.

Le projet cherche à étudier si des images synthétiques conditionnées par classe peuvent améliorer la classification des classes minoritaires. Il est destiné à un usage pédagogique, et non clinique.

## 2. Classes et déséquilibre

Les indices correspondent à l'ordre de `CLASSES` dans le module `dermagen/data.py` et aux métadonnées officielles MedMNIST. Les effectifs globaux proviennent du tableau 1 de la publication HAM10000 de Tschandl et al. (2018).

| Indice | Code | Classe | Images (HAM10000) | Part |
| --- | --- | --- | ---: | ---: |
| 0 | akiec | Kératoses actiniques et carcinomes intraépithéliaux | 327 | 3,3 % |
| 1 | bcc | Carcinomes basocellulaires | 514 | 5,1 % |
| 2 | bkl | Lésions bénignes de type kératosique | 1 099 | 11,0 % |
| 3 | df | Dermatofibromes | 115 | 1,1 % |
| 4 | mel | Mélanomes | 1 113 | 11,1 % |
| 5 | nv | Nævus mélanocytaires | 6 705 | 66,9 % |
| 6 | vasc | Lésions vasculaires | 142 | 1,4 % |
| | | **Total** | **10 015** | **100 %** |

Les pourcentages sont arrondis à une décimale. Ces chiffres décrivent les images du corpus source, pas des patients distincts ni les effectifs vérifiés séparément dans chaque partition de l'archive 64 × 64. Les effectifs par partition et par classe restent à confirmer à partir du fichier officiel.

La classe nv représente environ deux tiers des images et est environ 58 fois plus fréquente que df. Une exactitude globale favorable peut donc masquer de mauvaises performances sur les classes rares. Le protocole du projet prévoit notamment le F1 macro, l'exactitude équilibrée et le rappel par classe.

## 3. Partitions officielles

| Partition | Nombre | Part approximative | Rôle |
| --- | ---: | ---: | --- |
| Train | 7 007 | 70 % | Entraînement du CNN et des générateurs |
| Validation | 1 003 | 10 % | Choix des paramètres et des checkpoints avant gel |
| Test | 2 005 | 20 % | Évaluation finale uniquement |
| Total | 10 015 | 100 % | |

Ces effectifs sont confirmés par le site officiel MedMNIST et les constantes du projet. Le protocole prévoit de conserver les partitions et de ne pas utiliser le Test pour l'ajustement ou la génération d'exemples d'entraînement.

## 4. Prétraitement implémenté

Source : [dermagen/data.py](https://github.com/ZED-abd/dermagen-ai/blob/f888f381c473d0b17bdf03e0c8bcaf4cc9c4705b/dermagen/data.py).

- Chargement des tableaux de l'archive NPZ avec NumPy et `allow_pickle=False`.
- Vérification des dimensions (N, 64, 64, 3), du type uint8 et de la taille attendue de la partition.
- Validation des étiquettes entières, d'indices 0 à 6 et de forme (N,) ou (N,1).
- Conversion des images en float32, puis division par 255 pour obtenir des pixels dans [0,1].
- Mise à plat des étiquettes puis conversion en int64.
- La fonction `load_for_training` charge seulement Train et Validation.

Le module n'implémente ni redimensionnement supplémentaire, ni augmentation, ni rééquilibrage. Le README prévoit des scénarios de comparaison avec augmentation et sur-échantillonnage, mais leur exécution historique n'a pas été vérifiée.

Les tests du module utilisent des données factices. Le responsable technique a signalé dans l'issue #4 un échec HTTP 403 lors d'une tentative de téléchargement : le chargement de l'archive réelle dans ce module reste à vérifier.

## 5. Limites

- Fort déséquilibre entre classes et disponibilité limitée d'images pour df et vasc.
- Résolution réduite par rapport aux images d'origine : des détails fins peuvent être perdus.
- Représentativité limitée : les données proviennent de contextes de collecte particuliers. La couverture des phototypes et populations n'a pas été vérifiée pour ce projet.
- Une lésion peut être représentée par plusieurs images dans HAM10000. L'indépendance entre partitions au niveau patient ou lésion n'est pas établie dans les éléments accessibles ; un risque de fuite doit donc être considéré.
- Des images synthétiques peuvent reproduire des biais ou présenter des artefacts, sans garantir un gain de performance.
- Aucun usage diagnostique ni clinique n'est validé.

## 6. Droits (synthèse)

La distribution DermaMNIST constitue une exception à la licence générale des données MedMNIST : la source officielle indique **CC BY-NC 4.0**. HAM10000 est également indiqué sous CC BY-NC 4.0 dans sa publication d'origine. Le code officiel MedMNIST est sous Apache-2.0, licence distincte des données.

La réutilisation des données doit rester conforme aux conditions d'attribution et d'usage non commercial. Le dépôt DermaGen AI ne doit pas redistribuer les images brutes, les archives, ni les poids. Une fiche de droits plus détaillée est prévue ; aucune licence n'est attribuée au projet lui-même.

## 7. Sources (consultées le 22 décembre 2026)

- MedMNIST+, version 3.0 : https://zenodo.org/records/10519652
- Site MedMNIST : https://medmnist.com/v2
- Métadonnées officielles : https://github.com/MedMNIST/MedMNIST/blob/main/medmnist/info.py
- Yang et al., MedMNIST v2, Scientific Data (2023) : https://doi.org/10.1038/s41597-022-01721-8
- Tschandl, Rosendahl et Kittler, HAM10000, Scientific Data (2018), tableau 1 : https://doi.org/10.1038/sdata.2018.161
- Licence CC BY-NC 4.0 : https://creativecommons.org/licenses/by-nc/4.0/
- DermaGen AI, version examinée : https://github.com/ZED-abd/dermagen-ai/tree/f888f381c473d0b17bdf03e0c8bcaf4cc9c4705b
- Suivi technique : https://github.com/ZED-abd/dermagen-ai/issues/4

# DermaMNIST+ — données et droits

Vérification du 26 décembre 2026 pour [l’issue #3](https://github.com/ZED-abd/dermagen-ai/issues/3).

## Jeu utilisé

DermaGen AI utilise la variante RGB de 64 × 64 pixels de DermaMNIST+, distribuée dans [MedMNIST+ 3.0 sur Zenodo](https://zenodo.org/records/10519652) sous le nom `dermamnist_64.npz`. Les images dermatoscopiques proviennent de HAM10000, constitué à partir de collections autrichiennes et australiennes.

Les [métadonnées de MedMNIST](https://github.com/MedMNIST/MedMNIST/blob/main/medmnist/info.py) et le [chargeur du projet](../dermagen/data.py) indiquent **7 007 images pour Train, 1 003 pour Validation et 2 005 pour Test**. Le tableau reprend l’ordre des indices du chargeur et les effectifs globaux publiés dans le [tableau 1 de HAM10000](https://www.nature.com/articles/sdata2018161/tables/1).

| Indice | Code | Classe | Images |
| ---: | --- | --- | ---: |
| 0 | akiec | Kératoses actiniques et carcinomes intraépithéliaux | 327 |
| 1 | bcc | Carcinomes basocellulaires | 514 |
| 2 | bkl | Lésions bénignes de type kératosique | 1 099 |
| 3 | df | Dermatofibromes | 115 |
| 4 | mel | Mélanomes | 1 113 |
| 5 | nv | Nævus mélanocytaires | 6 705 |
| 6 | vasc | Lésions vasculaires | 142 |
| | | **Total** | **10 015** |

## Droits et publication

| Élément | Source et licence | Pratique du dépôt |
| --- | --- | --- |
| Images d’origine | [HAM10000, Tschandl et al., 2018](https://doi.org/10.1038/sdata.2018.161), CC BY-NC 4.0 | Citer les auteurs et renvoyer à la source sans joindre les images. |
| Archive dérivée | [DermaMNIST+ dans MedMNIST+ 3.0](https://zenodo.org/records/10519652), CC BY-NC 4.0 | Renvoyer à Zenodo. Conserver l’attribution et préciser les transformations lors d’un partage autorisé. |
| Code tiers | [MedMNIST](https://github.com/MedMNIST/MedMNIST/blob/main/LICENSE), Apache-2.0. Les autres dépendances sont détaillées dans la [fiche des licences](licenses.md). | Référencer les paquets. Respecter les notices propres à chaque logiciel en cas de redistribution. |

La [fiche des licences](licenses.md) précise les clauses applicables, les références à citer et les limites concernant les images générées et les poids.

## Limites de la vérification

La classe nv compte environ 58 fois plus d’images que df. Les deux régions de collecte limitent les conclusions sur la représentativité du corpus. Plusieurs clichés peuvent montrer une même lésion. L’indépendance des partitions par patient ou par lésion reste à vérifier.

Les effectifs proviennent des publications et des métadonnées. La vérification documentaire ne comprend ni un recomptage par classe dans chaque partition de l’archive ni une lecture du Test. La [fiche dataset](dataset_card.md) décrit les contrôles de format et la normalisation. Aucun fichier de données n’est joint.

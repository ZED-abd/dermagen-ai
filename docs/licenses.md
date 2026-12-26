# Licences, attribution et conditions de réutilisation

DermaGen AI · Vérification documentaire du 26 décembre 2026 · [Version examinée](https://github.com/ZED-abd/dermagen-ai/tree/b3831c4bf42147ffab37a3c3a3f8a1a3b792634c)

## Images et distribution

Les auteurs de [HAM10000, tableau 1](https://www.nature.com/articles/sdata2018161/tables/1) indiquent **CC BY-NC 4.0** pour les images sources. La notice [MedMNIST+ 3.0](https://zenodo.org/records/10519652) prévoit explicitement la même licence pour DermaMNIST, par exception au régime général CC BY 4.0 de la collection. La [fiche données et droits](dataset-licences.md) identifie l’archive et ses partitions.

Le [texte de CC BY-NC 4.0](https://creativecommons.org/licenses/by-nc/4.0/legalcode.fr) précise les conditions suivantes.

- **Articles 1 et 2(a).** La licence autorise la reproduction, le partage et l’adaptation à des fins non commerciales. La finalité de l’usage compte. Pour un usage commercial, il faut disposer d’une autre base d’autorisation.
- **Article 3(a).** Lors d’un partage, conserver les crédits, les mentions de droits et de garantie fournies, la référence à la source lorsque cela est raisonnablement possible et le lien vers la licence. Indiquer les modifications et conserver les indications de modifications antérieures.
- **Article 2(a)(5).** Ne pas ajouter de conditions ou de mesures techniques qui limiteraient les droits accordés aux destinataires.
- **Article 2(b).** Les droits relatifs à la vie privée et à l’image peuvent encore limiter la diffusion. Vérifier séparément les autorisations applicables avant toute publication d’exemples.

## Références à citer

- Philipp Tschandl, Cliff Rosendahl et Harald Kittler (2018), [HAM10000](https://doi.org/10.1038/sdata.2018.161), Scientific Data. [Collection source](https://doi.org/10.7910/DVN/DBW86T).
- Jiancheng Yang, Rui Shi et Bingbing Ni (2021), MedMNIST Classification Decathlon, ISBI, p. 191–195. [Référence bibliographique sur Zenodo](https://zenodo.org/records/10519652).
- Jiancheng Yang et al. (2023), [MedMNIST v2](https://doi.org/10.1038/s41597-022-01721-8), Scientific Data. [Distribution MedMNIST+ 3.0](https://doi.org/10.5281/zenodo.10519652), 2024.

Pour décrire le traitement du projet, préciser que [le chargeur](../dermagen/data.py) utilise la variante RGB 64 × 64 fournie par MedMNIST+, convertit les pixels en float32 et divise leurs valeurs par 255. Identifier séparément toute image synthétique ainsi que le modèle utilisé.

## Logiciels tiers

Les versions ci-dessous suivent [requirements-demo.txt](../requirements-demo.txt). Chaque lien renvoie au texte de licence du projet concerné.

| Composant | Version déclarée | Licence principale |
| --- | --- | --- |
| TensorFlow CPU | 2.20.0 | [Apache-2.0](https://github.com/tensorflow/tensorflow/blob/v2.20.0/LICENSE) |
| NumPy | 2.5.5 | [BSD-3-Clause](https://github.com/numpy/numpy/blob/v2.5.5/LICENSE.txt) |
| Keras | 3.16.0 | [Apache-2.0](https://github.com/keras-team/keras/blob/v3.16.0/LICENSE) |
| Gradio | 5.49.1 | [Apache-2.0](https://github.com/gradio-app/gradio/blob/gradio%405.49.1/LICENSE) |
| HTTPX avec option SOCKS | 0.29.0 | [BSD-3-Clause pour HTTPX](https://github.com/encode/httpx/blob/0.29.0/LICENSE.md) |
| MedMNIST, code de référence | Version non fixée dans le projet | [Apache-2.0](https://github.com/MedMNIST/MedMNIST/blob/main/LICENSE) |

Pour redistribuer un composant sous [Apache-2.0, section 4](https://www.apache.org/licenses/LICENSE-2.0#redistribution), joindre la licence, signaler les fichiers modifiés, conserver les mentions applicables dans les sources et reprendre les attributions pertinentes du fichier NOTICE lorsqu’il existe.

Pour NumPy et HTTPX, les trois clauses BSD exigent de conserver le copyright, les conditions et la décharge de responsabilité dans les sources ou dans les documents accompagnant les binaires. Toute utilisation des noms des auteurs ou contributeurs pour promouvoir un produit dérivé requiert leur autorisation écrite préalable.

Cette vérification couvre les licences principales des projets cités. Les composants intégrés aux distributions binaires et les dépendances indirectes, notamment celles de l’option SOCKS, restent à examiner avant de redistribuer un environnement complet.

## Modèles, démonstration et dépôt

Les [fiches CVAE](cvae_model_card.md) et [cGAN](cgan_model_card.md) décrivent les architectures. La version examinée ne fournit aucune licence spécifique pour les poids ou les sorties synthétiques. Leur redistribution reste à vérifier au cas par cas, notamment si une sortie reproduit une image du corpus.

Conformément aux [règles de publication du projet](sources.md), le dépôt exclut les archives de données, les images cliniques, les poids et les liens privés. La [démonstration](../dermagen/demo.py) est destinée à un usage pédagogique local. Les images générées ne valident aucun diagnostic.

Le choix d’une licence pour le code propre à DermaGen AI relève du propriétaire du dépôt. Cette fiche n’en attribue aucune.

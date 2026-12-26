# DermaGen AI · Réflexion éthique

Rapport validé le 26 décembre 2026 · [Issue #6](https://github.com/ZED-abd/dermagen-ai/issues/6)

## Usage pédagogique

Les images générées servent à étudier le conditionnement par classe et à comparer les stratégies d’augmentation d’un CNN. Lorsque des sorties sont montrées, leur légende doit indiquer leur origine synthétique et la classe demandée au générateur. Cette classe décrit le conditionnement appliqué. Elle ne constitue pas un diagnostic confirmé sur l’image.

## Biais et déséquilibre

Les effectifs globaux du corpus HAM10000 illustrent le déséquilibre du problème. Le corpus compte 6 705 images de nævus mélanocytaires et 115 images de dermatofibromes. Sur Test, le CNN réel reconnaît 96,94 % des nævus et 0,00 % des dermatofibromes. L’ajout d’images synthétiques peut rééquilibrer les effectifs d’entraînement, tout en reproduisant les biais ou le manque de diversité des exemples disponibles. La couverture des phototypes et des populations reste à vérifier. Les rappels publiés décrivent les classes de lésions, et la performance par sous-groupe démographique n’est pas documentée. [Fiche du jeu de données](https://github.com/ZED-abd/dermagen-ai/blob/87a8f78f7c7114edc7ffe208aaf3d90c4ad19c9a/docs/dataset_card.md) · [Mesures historiques](https://github.com/ZED-abd/dermagen-ai/blob/d4e125e6a6e6ecd355fc97119f648863a22b78c8/results/historical_metrics_full.csv)

## Mémorisation et confidentialité

Un générateur peut produire une image proche d’un exemple d’entraînement, notamment lorsque peu d’exemples sont disponibles pour une classe. Avant de diffuser des sorties autorisées, une recherche des voisins les plus proches dans Train et une inspection des correspondances suspectes peuvent aider à repérer une reproduction. La campagne documente un contrôle exploratoire des voisins retenus dans Train : aucune copie exacte parmi les voisins examinés (RMSE minimale 0,036663 pour CVAE et 0,059234 pour cGAN). Ce résultat limité, conservé dans la [relecture scientifique](report-review.md), ne permet pas d’exclure la mémorisation ni d’autoriser la diffusion. L’indépendance des partitions au niveau du patient ou de la lésion demeure également à vérifier. [Inventaire des artefacts](https://github.com/ZED-abd/dermagen-ai/blob/87a8f78f7c7114edc7ffe208aaf3d90c4ad19c9a/docs/sources.md)

Les données brutes, images cliniques, poids et liens privés doivent rester hors du dépôt. Les mesures agrégées constituent la base de l’analyse publique. Toute diffusion d’images requiert de vérifier leur provenance et les conditions de réutilisation documentées. [Données et droits](https://github.com/ZED-abd/dermagen-ai/blob/87a8f78f7c7114edc7ffe208aaf3d90c4ad19c9a/docs/dataset-licences.md)

## Qualité visuelle et risque d’interprétation

À 64 × 64 pixels, des détails dermatoscopiques fins peuvent être perdus. Une sortie plausible à l’œil peut présenter des artefacts, reproduire un petit nombre de motifs ou manquer de caractéristiques de la classe demandée. La qualité apparente, la diversité, la fidélité à la classe et l’utilité pour le classifieur exigent des vérifications distinctes. Les scores du CSV mesurent le comportement du CNN et ne valident pas la qualité médicale des images générées. [Fiches du CVAE](https://github.com/ZED-abd/dermagen-ai/blob/87a8f78f7c7114edc7ffe208aaf3d90c4ad19c9a/docs/cvae_model_card.md) · [Fiche du cGAN](https://github.com/ZED-abd/dermagen-ai/blob/87a8f78f7c7114edc7ffe208aaf3d90c4ad19c9a/docs/cgan_model_card.md)

## Précautions d’utilisation

- Réserver les images et les modèles aux démonstrations et exercices pédagogiques. DermaGen AI exclut tout usage comme dispositif de diagnostic ou comme aide à une décision clinique.
- Indiquer clairement la provenance synthétique des sorties et conserver la démonstration en local.
- Présenter les résultats avec leur partition, leur graine et la provenance des mesures. Les rappels vérifiés figurent dans l’[analyse des résultats](../results/README.md). Les 14 matrices de Validation et Test figé, deux matrices de référence et leurs agrégats ont été vérifiés à partir des artefacts historiques ([provenance](../results/historical_figures_provenance.md)), sans nouveau Test.

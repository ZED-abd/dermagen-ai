# Données locales — DermaMNIST+ 64 × 64

Ce dossier contient **uniquement ce guide et le script de téléchargement** dans Git. Tous les fichiers de données et exports locaux sont exclus par `.gitignore`. Les données, archives, poids, images cliniques et sorties d'entraînement ne doivent pas être ajoutés de force au dépôt.

1. Télécharger l'archive `dermamnist_64.npz` auprès de la [distribution officielle MedMNIST+ 3.0 sur Zenodo](https://zenodo.org/records/10519652), sous réserve des conditions de réutilisation. Ne pas choisir la variante 28 × 28.
2. Placer le fichier non modifié à `data/dermamnist_64.npz`, localement uniquement. La somme MD5 officielle est `b70a2f5635c6199aeaa28c31d7202e1f` ([métadonnées officielles](https://github.com/MedMNIST/MedMNIST/blob/main/medmnist/info.py)).
Le script d'acquisition utilise exclusivement l'URL Zenodo officielle, vérifie le MD5 avant le déplacement du fichier temporaire et refuse d'écraser une archive locale invalide. Après lecture des conditions ci-dessous, depuis la racine :

```sh
python data/download_dataset.py --accept-terms
python data/download_dataset.py --check-only
```

Un fichier correct est réutilisé sans requête réseau. En cas d'échec, aucune archive partielle n'est conservée. Aucun tableau n'est décodé par cette étape.

3. Depuis la racine du dépôt, vérifier l'intégrité, le format, les classes et les effectifs de Train/Validation sans entraînement :

```sh
python -m pip install -r requirements-demo.txt
python -m dermagen.verify_artifacts --data data/dermamnist_64.npz
```

Le chargeur utilise les partitions officielles (7 007 Train, 1 003 Validation, 2 005 Test), des images RGB 64 × 64 et les sept classes `akiec, bcc, bkl, df, mel, nv, vasc`. Il convertit les pixels uint8 en float32 et divise une seule fois par 255. La vérification décode exclusivement Train et Validation ; la somme de contrôle est calculée sur l'archive entière en tant que fichier, sans décoder les tableaux Test.

L'audit du 26/12 a déjà confirmé Train/Validation, y compris le MD5 et les quotas dérivés de Train ([checklist](../docs/release-checklist.md), [manifeste](../configs/historical_protocol.json)). Si l'acquisition échoue dans un environnement particulier, utiliser la source officielle depuis un environnement autorisé ; ne pas substituer une autre archive ni prétendre avoir réalisé un contrôle qui a échoué.

## Droits et limites

DermaMNIST est une exception non commerciale à la licence générale de MedMNIST : **CC BY-NC 4.0**. Citer MedMNIST+, les auteurs de HAM10000 et les références listées dans [la fiche des droits](../docs/dataset-licences.md) et [la fiche licences](../docs/licenses.md). Respecter les droits et autorisations applicables avant toute redistribution d'images ou de modèles, y compris les sorties synthétiques. Le projet a une finalité pédagogique ; aucun usage diagnostique ou clinique n'est validé.

Pour le travail local d'appréciation du modèle, utiliser exclusivement Train/Validation. Le Test déjà figé ne doit servir ni à ajuster les modèles ni à produire une nouvelle mesure pendant la reprise des livrables.

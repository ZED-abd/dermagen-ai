# DermaGen AI

Projet académique de génération conditionnelle d’images dermatologiques sur DermaMNIST+ (RGB, 64 × 64). L’objectif est de mesurer si des exemples synthétiques ajoutés au jeu d’entraînement améliorent la classification des classes minoritaires, et de comparer cette méthode à des alternatives simples.

**État de ce dépôt :** structure, chargement des partitions, CNN de référence sans augmentation, modèles génératifs modulaires AE, VAE, CVAE et cGAN, génération conditionnelle, métriques d’évaluation et interface Gradio locale. Le [notebook expérimental assaini](notebooks/DermaGen_AI.ipynb) et les [neuf notebooks numérotés](notebooks/README.md) sont disponibles sans sorties ni métadonnées privées ; les poids et archives restent locaux. Les tests ci-dessous ne reproduisent pas la campagne historique.

## Protocole

- Conserver les partitions officielles : 7 007 images d’entraînement, 1 003 de validation et 2 005 de test.
- Entraîner les générateurs et construire les variantes d’augmentation à partir de l’entraînement uniquement. Utiliser la validation pour arrêter ou comparer les choix avant le gel.
- Comparer un CNN sur données réelles avec augmentation classique, sur-échantillonnage, ajout synthétique par CVAE ou cGAN, et deux scénarios TSTR (entraînement synthétique, test réel).
- Après gel du protocole et des checkpoints, comparer le F1 macro, l’exactitude équilibrée et le rappel par classe sur le Test réel. Une seule graine ne permet pas de mesurer la robustesse.

## Vérification rapide (sans jeu de données)

Avec Python 3.12, créer un environnement virtuel dans le dépôt (`python -m venv .venv`). L’activer avec `source .venv/bin/activate` sous Linux/macOS ou `.venv\Scripts\Activate.ps1` sous Windows PowerShell. Puis exécuter :

```sh
python -m pip install -r requirements-demo.txt
python -m unittest discover -s tests -v
```

Les tests CNN et génératifs effectuent des mises à jour sur deux images factices. Le CVAE contrôle aussi la sauvegarde/relecture d'un modèle non entraîné sur le jeu réel, et le cGAN vérifie que les deux réseaux sont mis à jour. Pour charger les données réelles, récupérer `dermamnist_64.npz` depuis le [dépôt officiel MedMNIST+ sur Zenodo](https://zenodo.org/records/10519652), ou exécuter `python data/download_dataset.py --accept-terms` après lecture des conditions, puis appeler `load_for_training(chemin)` dans `dermagen.data` : seules les partitions Train et Validation sont ouvertes. Les images sont normalisées une seule fois et le Test reste réservé à l'évaluation après gel.

Le contrôle des agrégats ne requiert que la bibliothèque standard Python :

```sh
python results/verify_historical_figures.py
```

La [configuration GitHub Actions](.github/workflows/cpu-tests.yml) prévoit les mêmes tests CPU et contrôles de documentation (sans données réelles, poids ou secrets).

## Modèles génératifs

Les architectures des sections 05–08 du notebook expérimental sont reprises dans `dermagen/generative.py`. Elles prennent des images RGB 64 × 64 normalisées dans [0, 1] et un bruit de dimension 32. Le CVAE et le cGAN utilisent des conditions one-hot de taille 7 (ordre des classes dans `dermagen.data.CLASSES`).

```python
from dermagen.generative import build_ae, build_vae, build_cgan

ae = build_ae()
vae, decoder_vae = build_vae()
cvae, decoder_cvae = build_vae(conditional=True)
generator, discriminator, update_gan = build_cgan()
```

Les constructeurs ne chargent pas de données et ne lancent aucun entraînement. Les modèles initialisés ne sont pas des checkpoints de la campagne historique ; leurs sorties non entraînées ne sont pas des exemples médicaux. Pour le cGAN, `update_gan(images, classes)` reçoit un mini-lot normalisé et des indices entiers.

## Génération et évaluation

Le module `dermagen/evaluation.py` applique des quotas de classes identiques à un décodeur CVAE et à un générateur cGAN entraînés sur Train, en générant par mini-lots à partir d'une graine explicite. Les quotas ci-dessous sont **illustratifs** ; ils ne reproduisent pas les quotas historiques :

```python
from dermagen.evaluation import generate_conditioned, augment_training

quotas = {"akiec": 2, "df": 2, "vasc": 2}
# decoder_cvae et generator_cgan doivent déjà être entraînés sur Train.
x_cvae, y_cvae = generate_conditioned(decoder_cvae, quotas, seed=42)
x_cgan, y_cgan = generate_conditioned(generator_cgan, quotas, seed=42)
x_aug, y_aug = augment_training(x_train, y_train, x_cvae, y_cvae)
```

Les variantes conservent le même jeu réel ; les images de validation et Test ne sont pas augmentées. `classification_metrics(y_true, y_pred)` calcule la matrice de confusion, l'accuracy, le F1 macro, la balanced accuracy et les rappels par classe. `evaluate_frozen_test(model, chemin_npz, checkpoints_frozen=True)` n'ouvre Test qu'après confirmation explicite du gel (aucun fit, aucune sélection de modèle). Cette confirmation ne remplace pas la discipline expérimentale : évaluer une seule fois chaque scénario gelé, puis archiver les résultats.

[Mesures historiques agrégées](results/historical_metrics_full.csv) : sept scénarios sur Validation et Test, graine 42 (une seule campagne), retranscrits le 26 décembre à partir des sorties conservées dans le notebook. La [note de traçabilité](results/historical_metrics_provenance.md) précise le protocole, les quotas et les limites ; les quatre valeurs initiales restent dans `historical_metrics.csv`. Aucun fit ni nouveau score Test. Les [matrices et courbes historiques](results/historical_figures_provenance.md) et l’[analyse d’Ismail](results/README.md) sont disponibles ; la [réflexion éthique](docs/ethics.md) est distincte.

### Résultats principaux (Test historique figé, une graine)

| Scénario | Accuracy | F1 macro |
| --- | ---: | ---: |
| CNN réel seul | 68,93 % | 23,34 % |
| Augmentation classique | 67,88 % | 16,89 % |
| Sur-échantillonnage | 68,28 % | 28,64 % |
| Réel + CVAE | 68,23 % | 29,08 % |
| Réel + cGAN | 67,48 % | 16,68 % |
| TSTR CVAE | 41,70 % | 19,53 % |
| TSTR cGAN | 49,93 % | 21,63 % |

Le CVAE dépasse le sur-échantillonnage de 0,45 point de F1 macro sur Test, mais l’ordre s’inverse sur Validation. Une seule graine est documentée : aucune supériorité robuste ni validation clinique n’est démontrée. Voir les [mesures exactes](results/historical_metrics_full.csv) et leur [analyse](results/README.md).

## Reproductibilité et démonstration

- Graine de référence : 42. Les constructeurs des réseaux initialisent cette graine, et la génération conditionnelle utilise un générateur NumPy avec une graine explicite. Une graine fixe n'assure pas une identité bit à bit entre GPU, CPU ou versions logicielles.
- Environnement de vérification : Python 3.12, TensorFlow CPU 2.20.0, Keras 3.16.0, NumPy 2.5.5 et Gradio 5.49.1 (`requirements-demo.txt`). Ce n'est pas une preuve des versions historiques du notebook. Les tests s'exécutent sans archive réelle ni poids historiques.
- Distinguer les checkpoints de la campagne déjà gelée des modèles initialisés pour les tests ; aucun recalcul du Test pour cette étape.
- Exécuter la démonstration avec le **décodeur CVAE ou générateur cGAN entraîné sur Train** sauvegardé localement au format Keras. Exporter cet objet depuis le notebook privé avec `decoder_cvae.save("checkpoints/decoder_cvae.keras")` (adapter le nom à l'objet déjà entraîné), sans relancer d'entraînement ni versionner les poids.

```sh
python -m pip install -r requirements-demo.txt
python -m dermagen.demo --checkpoint checkpoints/decoder_cvae.keras
```

L'interface utilise un checkpoint explicitement choisi, propose les sept classes, 1 à 8 images et une graine. Elle n'accepte ni images cliniques ni uploads de modèles ; lancer uniquement avec un checkpoint local de confiance. Elle écoute exclusivement sur 127.0.0.1, sans lien public. Aucun modèle aléatoire n'est fourni en remplacement d'un checkpoint absent. Les sorties sont synthétiques et ne permettent aucun diagnostic. Le test d'interface s'effectue avec un modèle non entraîné ; il ne prouve pas la qualité des images historiques.

### Import des artefacts privés du notebook et contrôle sans entraînement

Le notebook a exporté un ZIP privé `DermaGen_AI_validation_et_poids.zip` ; ses poids seuls sont compatibles avec l'architecture conditionnelle du dépôt. Ne pas publier ce ZIP, les données ou les poids. Décompresser localement dans un dossier exclu de Git (par exemple `artifacts/`), puis vérifier :

```sh
python -m dermagen.verify_artifacts --data data/dermamnist_64.npz --cvae-weights artifacts/poids_inference/cvae_decodeur.weights.h5 --cgan-weights artifacts/poids_inference/cgan_generateur.weights.h5
python -m dermagen.demo --weights artifacts/poids_inference/cvae_decodeur.weights.h5 --model cvae
```

Les deux poids d’inférence originaux ont été chargés et les seize sorties de l’API Gradio locale vérifiées pixel à pixel en PNG sans perte le 26/12 ([preuve technique](docs/demo-validation.md)). Chaque artefact peut être vérifié séparément. La commande contrôle le MD5 officiel avant de charger exclusivement Train/Validation ; elle produit uniquement des agrégats et, pour les poids locaux de confiance, vérifie quatre sorties RGB à graine fixe, sans fit ni lecture des tableaux Test. Une vérification de forme ne prouve ni la provenance d'entraînement ni la qualité clinique. Pour le cGAN, choisir `--model cgan` et le fichier `cgan_generateur.weights.h5`. La démo reste locale.

## Organisation

- [`notebooks/`](notebooks/README.md) : notebook intégral assaini et neuf notebooks numérotés, indépendants sur fixtures.
- [`src/`](src/README.md) : utilitaires communs ; le paquet [dermagen/](dermagen/) préserve l’implémentation métier.
- [`demo/`](demo/README.md) : point d’entrée de la démonstration locale et consignes de remise privée.
- [`configs/`](configs/README.md) et [`data/`](data/README.md) : protocole attesté et acquisition locale, sans données versionnées.
- [`results/`](results/README.md) : résultats et figures agrégés de la campagne historique.
- [Rapport scientifique final (PDF, 7 pages)](report/DermaGen_AI_Rapport.pdf) : version révisée validée et intégrée par la PR #14.
- [Déroulé de soutenance (10 min)](docs/soutenance.md) : script de présentation, démonstration et questions.
- [Checklist finale](docs/release-checklist.md) : preuves, limites et conditions de publication.
- [Notes v1.0.0 (brouillon)](docs/release-notes-v1.0.0.md) : préparation, aucune release publiée.
- [`docs/sources.md`](docs/sources.md) : références, inventaire des artefacts et règles de publication.
- [`docs/roadmap.md`](docs/roadmap.md) : jalons de reproductibilité et de soutenance.

Le code cible TensorFlow/Keras et Google Colab ou Kaggle avec un objectif de plafond de 12 Go de VRAM ; aucune garantie de consommation universelle n’est établie. Les jeux de données, checkpoints et archives ne sont pas versionnés.

**Usage pédagogique uniquement.** Le projet ne valide ni un diagnostic ni un usage clinique ; les images générées ne doivent pas être utilisées à ces fins.

L’initialisation et le support technique des 21, 22, 23 et 24 décembre ont été préparés avec l’assistance d’un agent IA. Cette mention ne constitue pas une attribution de travail individuel aux membres de l’équipe.

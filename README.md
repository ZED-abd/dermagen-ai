# DermaGen AI

Projet académique de génération conditionnelle d’images dermatologiques sur DermaMNIST+ (RGB, 64 × 64). L’objectif est de mesurer si des exemples synthétiques ajoutés au jeu d’entraînement améliorent la classification des classes minoritaires, et de comparer cette méthode à des alternatives simples.

**État de ce dépôt :** structure, chargement des partitions et CNN de référence sans augmentation. Le notebook expérimental, ses poids et ses résultats historiques restent à part. Les tests ci-dessous ne reproduisent pas la campagne historique.

## Protocole

- Conserver les partitions officielles : 7 007 images d’entraînement, 1 003 de validation et 2 005 de test.
- Entraîner les générateurs et construire les variantes d’augmentation à partir de l’entraînement uniquement. Utiliser la validation pour arrêter ou comparer les choix avant le gel.
- Comparer un CNN sur données réelles avec augmentation classique, sur-échantillonnage, ajout synthétique par CVAE ou cGAN, et deux scénarios TSTR (entraînement synthétique, test réel).
- Après gel du protocole et des checkpoints, comparer le F1 macro, l’exactitude équilibrée et le rappel par classe sur le Test réel. Une seule graine ne permet pas de mesurer la robustesse.

## Vérification rapide (sans jeu de données)

Sur Python 3.12, installer NumPy et TensorFlow CPU dans un environnement virtuel, puis exécuter :

```sh
python -m pip install numpy tensorflow-cpu==2.20.0
python -m unittest discover -s tests -v
```

Le test CNN effectue une prédiction et une mise à jour sur deux images factices. Pour charger les données réelles, récupérer `dermamnist_64.npz` depuis le [dépôt officiel MedMNIST+ sur Zenodo](https://zenodo.org/records/10519652), puis appeler `load_for_training(chemin)` dans `dermagen.data` : seules les partitions Train et Validation sont ouvertes. Les images sont normalisées une seule fois et le Test reste réservé à l'évaluation après gel.

## Organisation

- [`notebooks/`](notebooks/README.md) : emplacement de la version assainie du notebook.
- [`docs/sources.md`](docs/sources.md) : références, inventaire des artefacts et règles de publication.
- [`docs/roadmap.md`](docs/roadmap.md) : jalons de reproductibilité et de soutenance.

Le code cible TensorFlow/Keras et Google Colab ou Kaggle avec un plafond de 12 Go de VRAM. Les jeux de données, checkpoints et archives ne sont pas versionnés.

**Usage pédagogique uniquement.** Le projet ne valide ni un diagnostic ni un usage clinique ; les images générées ne doivent pas être utilisées à ces fins.

L’initialisation et le support technique du 21 décembre ont été préparés avec l’assistance d’un agent IA. Cette mention ne constitue pas une attribution de travail individuel aux membres de l’équipe.

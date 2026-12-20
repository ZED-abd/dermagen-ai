# DermaGen AI

Projet académique de génération conditionnelle d’images dermatologiques sur DermaMNIST+ (RGB, 64 × 64). L’objectif est de mesurer si des exemples synthétiques ajoutés au jeu d’entraînement améliorent la classification des classes minoritaires, et de comparer cette méthode à des alternatives simples.

**État de ce dépôt :** structure et documentation initiales. Le notebook expérimental existe séparément ; son export public et les points d’entrée d’entraînement ne sont pas encore inclus. Aucune commande d’entraînement n’est annoncée avant leur publication.

## Protocole

- Conserver les partitions officielles : 7 007 images d’entraînement, 1 003 de validation et 2 005 de test.
- Entraîner les générateurs et construire les variantes d’augmentation à partir de l’entraînement uniquement. Utiliser la validation pour arrêter ou comparer les choix avant le gel.
- Comparer un CNN sur données réelles avec augmentation classique, sur-échantillonnage, ajout synthétique par CVAE ou cGAN, et deux scénarios TSTR (entraînement synthétique, test réel).
- Après gel du protocole et des checkpoints, comparer le F1 macro, l’exactitude équilibrée et le rappel par classe sur le Test réel. Une seule graine ne permet pas de mesurer la robustesse.

## Organisation

- [`notebooks/`](notebooks/README.md) : emplacement de la version assainie du notebook.
- [`docs/sources.md`](docs/sources.md) : références, inventaire des artefacts et règles de publication.
- [`docs/roadmap.md`](docs/roadmap.md) : jalons de reproductibilité et de soutenance.

Le code cible TensorFlow/Keras et Google Colab ou Kaggle avec un plafond de 12 Go de VRAM. Les jeux de données, checkpoints et archives ne sont pas versionnés.

**Usage pédagogique uniquement.** Le projet ne valide ni un diagnostic ni un usage clinique ; les images générées ne doivent pas être utilisées à ces fins.

L’initialisation de ce dépôt a été préparée avec l’assistance d’un agent IA. Cette mention ne constitue pas une attribution de travail individuel aux membres de l’équipe.

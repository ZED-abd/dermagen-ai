# DermaGen AI

Projet académique de génération conditionnelle d’images dermatologiques sur DermaMNIST+ (RGB, 64 × 64). L’objectif est de mesurer si des exemples synthétiques ajoutés au jeu d’entraînement améliorent la classification des classes minoritaires, et de comparer cette méthode à des alternatives simples.

**État de ce dépôt :** structure, chargement des partitions, CNN de référence sans augmentation et modèles génératifs modulaires AE, VAE, CVAE et cGAN. Le notebook expérimental, ses poids et ses résultats historiques restent à part. Les tests ci-dessous ne reproduisent pas la campagne historique.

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

Les tests CNN et génératifs effectuent des mises à jour sur deux images factices. Le CVAE contrôle aussi la sauvegarde/relecture d'un modèle non entraîné sur le jeu réel, et le cGAN vérifie que les deux réseaux sont mis à jour. Pour charger les données réelles, récupérer `dermamnist_64.npz` depuis le [dépôt officiel MedMNIST+ sur Zenodo](https://zenodo.org/records/10519652), puis appeler `load_for_training(chemin)` dans `dermagen.data` : seules les partitions Train et Validation sont ouvertes. Les images sont normalisées une seule fois et le Test reste réservé à l'évaluation après gel.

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

## Organisation

- [`notebooks/`](notebooks/README.md) : emplacement de la version assainie du notebook.
- [`docs/sources.md`](docs/sources.md) : références, inventaire des artefacts et règles de publication.
- [`docs/roadmap.md`](docs/roadmap.md) : jalons de reproductibilité et de soutenance.

Le code cible TensorFlow/Keras et Google Colab ou Kaggle avec un plafond de 12 Go de VRAM. Les jeux de données, checkpoints et archives ne sont pas versionnés.

**Usage pédagogique uniquement.** Le projet ne valide ni un diagnostic ni un usage clinique ; les images générées ne doivent pas être utilisées à ces fins.

L’initialisation et le support technique des 21 et 22 décembre ont été préparés avec l’assistance d’un agent IA. Cette mention ne constitue pas une attribution de travail individuel aux membres de l’équipe.

# DermaGen AI — v1.0.0 (brouillon de notes de version)

**Préparation interne, non publiée : aucun tag ni release créé.**

## Contenu candidat

- Neuf notebooks indépendants numérotés, de l’exploration à la démo, avec contrôles sur fixtures ; script de téléchargement officiel et utilitaires communs. Notebook Colab original assaini : 40 cellules, sorties et métadonnées privées supprimées, campagne complète et Test final désactivés par défaut.
- Pipeline RGB DermaMNIST+ 64 × 64, CNN, AE, VAE, CVAE et cGAN ; archive officielle et Train/Validation vérifiés.
- Comparaison historique de sept scénarios, 14 matrices originales Validation/Test, deux matrices de référence et neuf graphiques ; traçabilité et script de vérification des agrégats.
- Chargement des poids historiques CVAE/cGAN et validation locale réelle de Gradio ; format PNG sans perte.
- Structure `configs/`, dossier local `data/` avec guide, exclusions Git ; documentation dataset, architectures, éthique et rapport scientifique.
- 41 tests CPU réussis dans l’environnement de vérification isolé, dont les neuf notebooks en mode court et le téléchargement simulé, contrôles documentaires et configuration CI en lecture seule, garde-fous du notebook, sans nouvelle campagne ni nouveau Test.

## Avant de publier

- Rapport révisé validé par Zakaria, PR #14 fusionnée et issue #6 clôturée. [Déroulé de soutenance](soutenance.md) préparé ; répétition en équipe à effectuer avant la présentation.
- Choix de la licence du code propre, droits et éventuelle redistribution des sorties synthétiques à confirmer séparément par le propriétaire.
- Relire le dernier diff : pas de poids, images cliniques, données individuelles, sorties synthétiques ni liens privés. Les exemples et la vidéo d'inférence restent privés tant que leur diffusion n'est pas autorisée.
- Obtenir l'accord explicite du propriétaire avant création du tag ou release publique.

Projet pédagogique uniquement, non destiné au diagnostic clinique. Une seule graine historique, aucune conclusion de supériorité robuste.

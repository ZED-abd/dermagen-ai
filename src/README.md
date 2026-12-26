# Code réutilisable

Le paquet métier [dermagen/](../dermagen/) demeure la source des modèles, du chargement des données, de l'évaluation et de l'application. Il n'est pas dupliqué ni déplacé pour garder les imports, les tests et les poids existants compatibles.

Le dossier `src/` contient [notebook_support.py](notebook_support.py), les utilitaires communs des neuf notebooks numérotés : manifeste, entrées factices par défaut, accès explicite à Train/Validation après contrôle du MD5, configuration GPU, graine et nouveaux dossiers de campagne locaux. Toute nouvelle campagne est séparée des artefacts historiques, jamais enregistrée dans Git.

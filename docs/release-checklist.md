# Checklist technique avant v1.0.0 — audit du 26 décembre 2026

Périmètre : branche main examinée au [commit f0a5049](https://github.com/ZED-abd/dermagen-ai/commit/f0a504995beaffc6ee758a3f9d1777b788630983). Document de soutien technique préparé avec assistance IA ; ne se substitue pas aux livrables individuels. Aucune release publiée.

## Contrôles réalisés

- [x] Installation des dépendances déclarées dans un environnement virtuel Python 3.12.
- [x] `python -m compileall -q dermagen tests` : réussi.
- [x] `python -m unittest discover -s tests -v` : 20/20 réussis (CPU, fixtures synthétiques) après installation. Avertissement TensorFlow cGAN non bloquant ; pas de campagne réelle relancée.
- [x] Fiches dataset/CVAE/cGAN disponibles sur main ; la PR #8 a été fusionnée avant cet audit.
- [x] [Quatre mesures historiques](../results/historical_metrics.csv) préservées ; aucune nouvelle évaluation Test effectuée.

## Points à terminer par leurs responsables

- [ ] Vérifier le chargeur du dépôt avec l'archive officielle DermaMNIST+ 64×64, uniquement Train/Validation ; ne pas réévaluer Test pour ajuster.
- [ ] Valider la démonstration locale avec un checkpoint déjà entraîné sur Train et les exemples visuels autorisés ; ne versionner aucun poids ni donnée brute.
- [ ] Amine : finaliser la documentation dataset/licences (#3) et vérifier les fiches modèle (#4).
- [ ] Ismail : finaliser l'interprétation des résultats (#5), l'éthique et le rapport 6–8 pages (#6) sur sa branche ; ne pas fusionner de livrable non validé.
- [ ] Relecture commune et préparation des 10 minutes de soutenance ; confirmer compatibilité Colab/Kaggle ≤12 Go VRAM à partir des preuves de la campagne.
- [ ] Revue des différences, auteur et licences, absence de données, checkpoints et liens privés ; obtenir l'accord du propriétaire avant toute release ou démonstration publique.

## Soutenance : déroulé indicatif (10 min)

1. Question, données et limites (2 min).
2. Pipeline et architectures (3 min).
3. Comparaison des variantes, F1 macro et limites de la graine unique (3 min).
4. Démonstration locale et perspectives sans usage clinique (2 min).

Verdict : **préparation technique substantielle, version non publiable en l'état**. Quatre jalons techniques sur sept étaient validés lors du suivi précédent ; l'audit final est partiel tant que les livrables documentaires et la reproduction sur données réelles ne sont pas validés. 

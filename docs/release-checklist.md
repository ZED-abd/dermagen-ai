# Checklist technique avant v1.0.0 — audit du 26 décembre 2026

Périmètre : branche main examinée au [commit f0a5049](https://github.com/ZED-abd/dermagen-ai/commit/f0a504995beaffc6ee758a3f9d1777b788630983). Document de soutien technique préparé avec assistance IA ; ne se substitue pas aux livrables individuels. Aucune release publiée.

## Contrôles réalisés

- [x] Installation des dépendances déclarées dans un environnement virtuel Python 3.12.
- [x] `python -m compileall -q dermagen tests` : réussi.
- [x] `python -m unittest discover -s tests -v` : 20/20 réussis (CPU, fixtures synthétiques) après installation. Avertissement TensorFlow cGAN non bloquant ; pas de campagne réelle relancée.
- [x] Fiches dataset/CVAE/cGAN disponibles sur main ; la PR #8 a été fusionnée avant cet audit.
- [x] [Quatre mesures historiques](../results/historical_metrics.csv) préservées ; aucune nouvelle évaluation Test effectuée.

## Points à terminer par leurs responsables

- [x] Vérifier le chargeur du dépôt avec l'archive officielle DermaMNIST+ 64×64, uniquement Train/Validation (audit Colab ci-dessous) ; Test non réévalué.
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

## Addendum technique — 26 décembre (seconde passe)

- [x] Relecture du notebook expérimental privé : 7 scénarios de Validation et 7 du Test figé, avec scores et rappels. Les [mesures agrégées complètes et leur provenance](../results/historical_metrics_provenance.md) sont disponibles pour #5/#6. Les valeurs précédentes sont préservées, aucun nouveau Test.
- [x] Import local explicite des poids d'inférence exportés par le notebook (`.weights.h5`) : le dépôt propose maintenant une commande de validation sans entraînement ni lecture des tableaux Test, et le mode démo correspondant. La sérialisation et le rejet de poids de topologie incompatible ont été testés sur fixtures.
- [x] Nouvelle vérification CPU dans un environnement propre : compilation, 25 tests réussis sur fixtures et contrôle des agrégats historiques. Les avertissements TensorFlow n’ont pas bloqué les tests.
- [x] **Données réelles vérifiées dans un notebook Colab CPU séparé, le 26/12.** Le chargeur du commit `b3831c4` a reçu l’archive officielle Zenodo ; MD5 `b70a2f5635c6199aeaa28c31d7202e1f` confirmé, Train `(7007, 64, 64, 3)` et Validation `(1003, 64, 64, 3)` en float32, min/max 0/1 et sept classes présentes. Effectifs Train dans l'ordre officiel : 228, 359, 769, 80, 779, 4693, 99 ; Validation : 33, 52, 110, 12, 111, 671, 14. Les quotas reproduits sont 131 akiec, 279 df, 260 vasc (670). Aucun fit ni lecture des tableaux Test. Le téléchargement local avait échoué par HTTP 403 ; Colab a résolu ce blocage.
- [ ] Vérifier les deux fichiers privés `.weights.h5` avec `python -m dermagen.verify_artifacts` et la galerie Gradio du dépôt. L'archive existe dans les sorties sauvegardées du notebook original, mais son téléchargement automatique n'a pas abouti. Aucun modèle aléatoire ne doit être présenté comme entraîné ; aucune validation des vrais poids dans le dépôt n'est revendiquée.
- [ ] Compléter les livrables de #3 à #6 et la relecture de soutenance avant tag/release.

Résumé : la modularisation, la traçabilité et la validation du chargeur réel sont avancées ; les poids historiques restent à vérifier dans le dépôt. Assistance IA, aucune publication de données ou poids.

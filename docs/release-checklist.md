# Checklist technique avant v1.0.0 — état au 26 décembre 2026

Document de soutien technique avec assistance IA ; ne remplace pas les livrables des contributeurs. **Aucune release ni tag créé.**

## Contrôles réalisés

- [x] Nouvelle installation isolée en Python 3.12.16 à partir de requirements-demo.txt, pip check sans conflit, compilation et **41/41 tests CPU** sur fixtures (33 précédents, 6 contrôles d’acquisition et 2 contrôles des neuf notebooks, dont leur exécution complète par défaut), aucun skip. Avertissements TensorFlow/Gradio non bloquants.
- [x] Notebook original assaini : 40 cellules, aucune sortie, donnée, archive encodée, lien privé ou métadonnée personnelle incorporée. Syntaxe/format et exécution courte complète testés sur une archive **factice** sans tableaux Test, avec drapeaux d'entraînement complet, Test final, démo et export désactivés. Aucun modèle de la campagne réentraîné.
- [x] Archive officielle Zenodo et chargeur vérifiés dans un notebook Colab CPU séparé : MD5 `b70a2f5635c6199aeaa28c31d7202e1f`, Train `(7007, 64, 64, 3)` et Validation `(1003, 64, 64, 3)` en float32, min/max 0/1, sept classes. Effectifs Train : 228, 359, 769, 80, 779, 4693, 99 ; Validation : 33, 52, 110, 12, 111, 671, 14. Quotas : 131 akiec, 279 df, 260 vasc (670). Aucun nouvel accès aux tableaux Test.
- [x] ZIP original retrouvé, SHA-256 identique à l'export sauvegardé du notebook ; les deux véritables poids passent `verify_artifacts.py` sur CPU. Galerie Gradio locale testée avec seize sorties PNG identiques pixel à pixel aux callbacks ; [preuve](demo-validation.md). Aucune publication de poids ni d'exemples.
- [x] Sept scénarios et tableaux historiques Validation/Test figé ; 14 matrices d'origine et 2 référence, 140 valeurs de scores/rappels contrôlées à partir des comptes archivés, 11 journaux (1 partiel), 9 figures. [Provenance](../results/historical_figures_provenance.md). Aucun nouveau Test.
- [x] Structure configs/data, guide d'acquisition et exclusions Git ; vérification des fichiers privés.
- [x] Neuf notebooks numérotés conformément au parcours initial et au cahier des charges : tests d’exécution indépendants sur fixtures, sans nouveau Test ni entraînement réel. Notebook intégral conservé sans modification.
- [x] Script data/download_dataset.py : téléchargement officiel avec consentement aux conditions, vérification MD5 et nettoyage des fichiers incomplets. Tests réseau simulés ; archive officielle déjà vérifiée séparément. Dossiers src/ et demo/ complétés, aucun poids ou donnée réelle publié.
- [x] Liens relatifs des documents et illustration locale du rapport : deux nouveaux tests ; 17 liens GitHub versionnés vérifiés lors de l’audit précédent dans l’historique, aucun fichier référencé manquant. Les dépendances réseau des liens externes ne sont pas une garantie.
- [x] Configuration GitHub Actions CPU, droits lecture seule, sans artefacts privés ni secrets ; les résultats locaux sont indépendants des exécutions GitHub.
- [x] Amine : documentation dataset/licences et fiches modèles (#3/#4) intégrées et issues clôturées.
- [x] Ismail : analyse des résultats (#5) et rapport/éthique (#6) intégrés et issues clôturées. La PR #14 contient le rapport scientifique révisé accepté par Zakaria.
- [x] [Relecture scientifique](report-review.md) : 42 scores du rapport révisé cohérents avec la campagne archivée ; matrices et effectifs vérifiés.
- [x] [Notes de version v1.0.0](release-notes-v1.0.0.md) préparées sans tag ni publication.

## Derniers points

- [x] Rapport révisé validé par Zakaria (PR #14, issue #6 clôturée) et [déroulé de soutenance](soutenance.md) préparé (#2).
- [ ] Répétition orale réelle des trois membres : chacun vérifie son temps et son rôle. Ce document ne prétend pas qu’elle a eu lieu.
- [ ] Validation des droits de diffusion d'éventuelles sorties synthétiques et de la licence du code propre. Vidéo et exemples remis privément au propriétaire ; aucune diffusion publique sans revue.
- [ ] Obtenir accord du propriétaire avant toute release publique et publier seulement après validation finale.
- [ ] Si une nouvelle campagne est autorisée ultérieurement, confirmer la consommation GPU sur cette campagne ; les mesures déjà archivées sont échantillonnées et ne prouvent pas un plafond universel. Aucun réentraînement nécessaire pour préparer cette version.

## Soutenance (10 min)

1. Problématique, données et limites (2 min).
2. Pipeline et architectures (3 min).
3. Comparaison des variantes, F1 macro et limites de la graine unique (3 min).
4. Démonstration locale et perspectives sans usage clinique (2 min).

Verdict : **périmètre technique vérifié sur les artefacts réellement fournis ; candidat à v1.0.0, répétition collective et décision sur les droits avant publication.**

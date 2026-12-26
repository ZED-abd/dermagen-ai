# Checklist technique avant v1.0.0 — état au 26 décembre 2026

Document de soutien technique avec assistance IA ; ne remplace pas les livrables des contributeurs. **Aucune release ni tag créé.**

## Contrôles réalisés

- [x] Installation des dépendances en Python 3.12 ; compilation et **31/31 tests CPU** sur fixtures, dont contrôle du notebook public et du manifeste. Avertissements TensorFlow non bloquants.
- [x] Notebook original assaini : 40 cellules, aucune sortie, donnée, archive encodée, lien privé ou métadonnée personnelle incorporée. Syntaxe/format et exécution courte complète testés sur une archive **factice** sans tableaux Test, avec drapeaux d'entraînement complet, Test final, démo et export désactivés. Aucun modèle de la campagne réentraîné.
- [x] Archive officielle Zenodo et chargeur vérifiés dans un notebook Colab CPU séparé : MD5 `b70a2f5635c6199aeaa28c31d7202e1f`, Train `(7007, 64, 64, 3)` et Validation `(1003, 64, 64, 3)` en float32, min/max 0/1, sept classes. Effectifs Train : 228, 359, 769, 80, 779, 4693, 99 ; Validation : 33, 52, 110, 12, 111, 671, 14. Quotas : 131 akiec, 279 df, 260 vasc (670). Aucun nouvel accès aux tableaux Test.
- [x] ZIP original retrouvé, SHA-256 identique à l'export sauvegardé du notebook ; les deux véritables poids passent `verify_artifacts.py` sur CPU. Galerie Gradio locale testée avec seize sorties PNG identiques pixel à pixel aux callbacks ; [preuve](demo-validation.md). Aucune publication de poids ni d'exemples.
- [x] Sept scénarios et tableaux historiques Validation/Test figé ; 14 matrices d'origine et 2 référence, 140 valeurs de scores/rappels contrôlées à partir des comptes archivés, 11 journaux (1 partiel), 9 figures. [Provenance](../results/historical_figures_provenance.md). Aucun nouveau Test.
- [x] Structure configs/data, guide d'acquisition et exclusions Git ; vérification des fichiers privés.
- [x] Amine : documentation dataset/licences et fiches modèles (#3/#4) intégrées et issues clôturées.
- [x] Ismail : analyse des résultats (#5) intégrée, vérifiée et issue clôturée ; rapport et éthique disponibles sur main (#6).
- [x] [Relecture scientifique](report-review.md) : 42 scores du rapport cohérents avec la campagne archivée, propositions d'actualisation mineures.
- [x] [Notes de version v1.0.0](release-notes-v1.0.0.md) préparées sans tag ni publication.

## Derniers points

- [ ] Validation finale commune du rapport et de ses petites actualisations (#6) et répétition de soutenance (#2).
- [ ] Validation des droits de diffusion d'éventuelles sorties synthétiques et de la licence du code propre. Vidéo et exemples remis privément au propriétaire ; aucune diffusion publique sans revue.
- [ ] Obtenir accord du propriétaire avant toute release publique et publier seulement après validation finale.
- [ ] Si une nouvelle campagne est autorisée ultérieurement, confirmer la consommation GPU sur cette campagne ; les mesures déjà archivées sont échantillonnées et ne prouvent pas un plafond universel. Aucun réentraînement nécessaire pour préparer cette version.

## Soutenance (10 min)

1. Problématique, données et limites (2 min).
2. Pipeline et architectures (3 min).
3. Comparaison des variantes, F1 macro et limites de la graine unique (3 min).
4. Démonstration locale et perspectives sans usage clinique (2 min).

Verdict : **périmètre technique vérifié sur les artefacts réellement fournis ; candidat à v1.0.0, validation collective et droits avant publication.**

# Relecture scientifique du rapport

Audit du 26 décembre 2026 sur la version intégrée par la PR #11, [rapport PDF](../report/DermaGen_AI_Rapport.pdf) et [analyse](../results/README.md). PDF de sept pages A4, texte sélectionnable. Relecture en support technique, sans modifier les fichiers d'Ismail.

| Page | Contrôle | Résultat |
| --- | --- | --- |
| 1 | Objectif, contexte et prudence | Cohérents. |
| 2 | Dataset, résolution, classes, partitions | Conformes ; actualiser les effectifs du nouvel audit Train/Validation et le MD5. |
| 3–4 | CNN, AE, VAE, CVAE, cGAN ; 7 scénarios, 12/15 époques, 670 exemples supplémentaires | Conformes aux architectures, au notebook et aux sources historiques. |
| 5 | 42 valeurs de scores des 7 scénarios sur Validation/Test, arrondis | Concordance exacte avec le CSV historique complet ; 14 matrices d'origine sont désormais disponibles. |
| 6 | Interprétation des rappels et conclusions | Correctes et prudentes ; ajouter éventuellement les constats exploratoires de voisinage (ci-dessous). |
| 7 | Limites et éthique | Appropriées ; maintenir la distinction entre validation technique et clinique. |

Les écarts CVAE–sur-échantillonnage sont de +0,4461 point de F1 macro sur Test et −0,8264 point sur Validation. Cette inversion et la graine unique ne démontrent aucune supériorité générale. Les chiffres vérifiés ne justifient aucun réajustement sur Test.

Suggestions mineures pour la prochaine version :
- Préciser les effectifs Train (228, 359, 769, 80, 779, 4693, 99) et Validation (33, 52, 110, 12, 111, 671, 14), l'ordre officiel des classes et le MD5 vérifiés dans l'audit Colab.
- Intégrer ou référencer les matrices et courbes [de provenance vérifiée](../results/historical_figures_provenance.md) sans inventer de données manquantes.
- Distinguer la disponibilité du contrôle exploratoire du voisin retenu (0 copie exacte observée parmi ces voisins ; RMSE minimale CVAE 0,036663 et cGAN 0,059234) de l'impossibilité d'exclure la mémorisation.
- Consigner séparément la [nouvelle validation locale des poids et de Gradio](demo-validation.md) ; elle ne confère pas de validité clinique.

Verdict : cohérence scientifique des chiffres et du protocole confirmée. Révision mineure de la fraîcheur des preuves et relecture finale par l'équipe encore nécessaires. Aucun entraînement ni nouvelle lecture des tableaux Test.

## Validation de la version révisée — PR #14

La version de sept pages révisée par Ismail, [commit bab44ad](https://github.com/ZED-abd/dermagen-ai/commit/bab44ad6fe905b860ce8e7031e2c24e5da3e2de3), a été relue : les 42 scores correspondent au CSV, les effectifs et le MD5 sont intégrés, la figure originale de Validation est présente, le contrôle exploratoire des voisins et ses limites sont expliqués. Zakaria a approuvé la fusion le 26 décembre 2026. La [PR #14](https://github.com/ZED-abd/dermagen-ai/pull/14) a été fusionnée sur main et l’[issue #6](https://github.com/ZED-abd/dermagen-ai/issues/6) clôturée. Les suggestions ci-dessus décrivent donc la relecture initiale, et non des écarts encore ouverts. La répétition orale commune et les droits de diffusion restent distincts de cette validation.

# Traçabilité des métriques historiques — relecture du 26 décembre 2026

`historical_metrics_full.csv` est une transcription des tableaux de sortie **déjà enregistrés** dans le notebook expérimental privé DermaGen-AI.ipynb, section 10, cellules de comparaison Validation et Test final figé (cellules 35 et 36 dans la version relue). Il ne s’agit ni d’un réentraînement ni d’une réévaluation. Les quatre valeurs arrondies du CSV historique initial sont conservées séparément.

- Archive : DermaMNIST+ 64 × 64 RGB, [Zenodo v3.0](https://zenodo.org/records/10519652), MD5 officiel `b70a2f5635c6199aeaa28c31d7202e1f`.
- Train : 7 007 ; Validation : 1 003 ; Test : 2 005. Graine unique 42. Classes : akiec, bcc, bkl, df, mel, nv, vasc.
- Quotas historiques calculés sur Train : 131 akiec, 279 df, 260 vasc, soit 670 images par générateur et autant de répétitions pour le sur-échantillonnage. TSTR : 256 images synthétiques par classe, entraînement uniquement synthétique.
- Les sept CNN ont suivi le protocole enregistré (12 époques, même nombre de mises à jour, comparaison par argmax), avec 15 époques pour les générateurs. Le notebook conserve l'indication du gel des checkpoints avant l'évaluation Test.
- Les rappels et scores proviennent des tableaux affichés à six décimales. La balanced accuracy correspond à la moyenne des sept rappels aux arrondis près. Les résultats sont en proportions, non en pourcentages.
- Le notebook indique un maximum GPU **échantillonné** de 387 Mio pour le CNN de référence, 649 Mio pour les CNN comparés ; le pic TensorFlow affiché en fin de démonstration est 92,8 Mio (hors pilote). Ce ne sont pas des mesures de pic global continu, ni une nouvelle garantie de compatibilité.
- Références de reproductibilité : section 01 affiche Python 3.13.18, TensorFlow 2.22.0, Keras 3.15.1 et Tesla T4 pour la campagne historique. L’environnement CPU du dépôt est distinct.
- Le résultat historique à une seule graine ne permet pas de conclure à un effet robuste du CVAE ou du cGAN. Aucun usage clinique. Aucune image, aucun poids, aucune archive ni lien privé n’est publié dans cette note.

Ce tableau agrégé est une source technique pour les contributions #5 et #6 ; il ne se substitue pas à l'interprétation et au rapport d'Ismail.

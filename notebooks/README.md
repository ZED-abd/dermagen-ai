# Notebooks

[DermaGen_AI.ipynb](DermaGen_AI.ipynb) est la version publique assainie du notebook expérimental fourni par les auteurs. L'original demeure inchangé. Les cellules, les structures de modèles et les observations historiques sont conservées ; les sorties, compteurs d'exécution, métadonnées personnelles et exports binaires incorporés ont été retirés.

## Exécution technique

1. Ouvrir le notebook avec Jupyter ou Colab dans une session Python fraîche disposant de TensorFlow/Keras, NumPy, pandas, Matplotlib et scikit-learn.
2. Laisser tous les interrupteurs de la section 03 à `False` : cette exécution effectue des contrôles sur de petits lots Train/Validation (y compris une mise à jour par architecture) sans lancer de campagne intégrale, restaurer de checkpoint, lire le Test réel ni publier de lien de démo.
3. Le notebook télécharge l'archive officielle DermaMNIST+ 64 × 64 et vérifie son MD5 ; seules les données Train/Validation sont décodées en mode court. Voir [le guide du dataset](../data/README.md).
4. Les interrupteurs de campagne GPU nécessitent un runtime GPU validé. `TRAIN_FULL` active la référence et les comparaisons génératives ; `EVALUER_TEST_FIGE` est indépendant et ne doit pas être activé pour préparer la soutenance. `EXPORTER_ARTEFACTS` est facultatif et ne crée qu'un ZIP local.
5. La démo Gradio est désactivée et, même activée, ne partage pas de lien public. Les poids originaux restent externes au dépôt. Utiliser le script de validation d'artefacts et la démo du dépôt pour examiner ces poids sans relancer l'entraînement.

Les résultats scientifiques cités dans le Markdown proviennent de la campagne historique, pas de la version nettoyée. Aucune nouvelle campagne ni mesure Test n'a été exécutée pour assainir ce notebook. Voir [l'inventaire des sources](../docs/sources.md).

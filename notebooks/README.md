# Notebooks

[DermaGen_AI.ipynb](DermaGen_AI.ipynb) est la version publique assainie du notebook expérimental fourni par les auteurs. L'original demeure inchangé. Les cellules, les structures de modèles et les observations historiques sont conservées ; les sorties, compteurs d'exécution, métadonnées personnelles et exports binaires incorporés ont été retirés.

## Parcours numéroté demandé dans le cahier des charges

| Notebook indépendant | Étape | Sections du notebook intégral |
| --- | --- | --- |
| [01_data_exploration.ipynb](01_data_exploration.ipynb) | Données et exploration | 01–03 |
| [02_baseline_cnn.ipynb](02_baseline_cnn.ipynb) | CNN de référence | 04 |
| [03_autoencoder.ipynb](03_autoencoder.ipynb) | Auto-encodeur | 05 |
| [04_vae.ipynb](04_vae.ipynb) | VAE | 06 |
| [05_cvae.ipynb](05_cvae.ipynb) | CVAE | 07 |
| [06_conditional_gan.ipynb](06_conditional_gan.ipynb) | cGAN | 08 |
| [07_synthetic_generation.ipynb](07_synthetic_generation.ipynb) | Génération et quotas | 09 |
| [08_evaluation.ipynb](08_evaluation.ipynb) | Sept scénarios historiques et métriques | 10 |
| [09_demo.ipynb](09_demo.ipynb) | Galerie et Gradio locale | 11 |

1. Cloner [le dépôt](https://github.com/ZED-abd/dermagen-ai) dans Jupyter/Colab ou Kaggle. Sur Colab, la commande `!git clone https://github.com/ZED-abd/dermagen-ai.git` suivie de `%cd dermagen-ai` donne accès aux modules. Dans Jupyter local, ouvrir les notebooks depuis le dépôt cloné (Python 3.12 et dépendances de [requirements-demo.txt](../requirements-demo.txt)). Utiliser un kernel frais par notebook, notamment avant la configuration GPU.
2. Exécuter les neuf notebooks séparément dans l'ordre. Ils réutilisent le [paquet métier](../dermagen/) et les [utilitaires communs](../src/notebook_support.py). Les paramètres `RUN_TRAINING`, `USE_LOCAL_DATA`, `USE_HISTORICAL_WEIGHTS` et `LAUNCH_LOCAL` sont tous désactivés par défaut. Aucune donnée réelle, sortie privée, interface publiée ni entraînement complet n'est nécessaire.
3. Pour une **nouvelle** campagne autorisée, acquérir le dataset via [le script de téléchargement](../data/download_dataset.py), puis activer explicitement la branche correspondante ; les modèles sont enregistrés dans un nouveau sous-dossier local de `artifacts/numbered_runs/`. Ces étapes isolées expliquent et testent chaque architecture ; elles ne prétendent pas reproduire bit à bit la campagne historique. Le notebook intégral reste la référence du protocole comparatif, notamment les sept entraînements et l'évaluation après gel.
4. Pour les vrais poids et les sorties historiques, suivre [la procédure de vérification](../docs/demo-validation.md). Le notebook 08 lit exclusivement les résultats agrégés archivés et contrôle leurs matrices. Aucun nouveau Test ne doit être effectué pour la soutenance.

## Exécution technique du notebook intégral

1. Ouvrir le notebook avec Jupyter ou Colab dans une session Python fraîche disposant de TensorFlow/Keras, NumPy, pandas, Matplotlib et scikit-learn.
2. Laisser tous les interrupteurs de la section 03 à `False` : cette exécution effectue des contrôles sur de petits lots Train/Validation (y compris une mise à jour par architecture) sans lancer de campagne intégrale, restaurer de checkpoint, lire le Test réel ni publier de lien de démo.
3. Le notebook télécharge l'archive officielle DermaMNIST+ 64 × 64 et vérifie son MD5 ; seules les données Train/Validation sont décodées en mode court. Voir [le guide du dataset](../data/README.md).
4. Les interrupteurs de campagne GPU nécessitent un runtime GPU validé. `TRAIN_FULL` active la référence et les comparaisons génératives ; `EVALUER_TEST_FIGE` est indépendant et ne doit pas être activé pour préparer la soutenance. `EXPORTER_ARTEFACTS` est facultatif et ne crée qu'un ZIP local.
5. La démo Gradio est désactivée et, même activée, ne partage pas de lien public. Les poids originaux restent externes au dépôt. Utiliser le script de validation d'artefacts et la démo du dépôt pour examiner ces poids sans relancer l'entraînement.

Les résultats scientifiques cités dans le Markdown proviennent de la campagne historique, pas de la version nettoyée. Aucune nouvelle campagne ni mesure Test n'a été exécutée pour assainir ce notebook. Voir [l'inventaire des sources](../docs/sources.md).

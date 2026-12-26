# Configuration et traçabilité

[`historical_protocol.json`](historical_protocol.json) consigne les paramètres **attestés** de la campagne historique à une seule graine et les résultats de l'audit du chargeur officiel (Train/Validation). Il complète la [note de provenance](../results/historical_metrics_provenance.md), les [agrégats archivés](../results/historical_metrics_full.csv) et la [checklist](../docs/release-checklist.md). Ce manifeste est déclaratif et **partiel** : il n'est pas un script d'entraînement et ne prétend pas décrire tous les hyperparamètres, les chemins privés ou les états d'optimiseur de la campagne d'origine.

Le code lit le dataset et les poids par leurs chemins locaux explicites (voir [le guide de données](../data/README.md)); il ne consomme pas automatiquement le JSON. Le prétraitement indiqué dans celui-ci est celui du chargeur actuel, appliqué et contrôlé sur Train/Validation lors de l'audit Colab.

L'environnement CPU courant est séparé de l'environnement historique. Installer seulement les [dépendances de vérification](../requirements-demo.txt) dans un environnement Python 3.12. Exemples de commandes prises en charge :

```sh
python -m dermagen.verify_artifacts --data data/dermamnist_64.npz
python -m dermagen.verify_artifacts --cvae-weights artifacts/poids_inference/cvae_decodeur.weights.h5 --cgan-weights artifacts/poids_inference/cgan_generateur.weights.h5
python -m dermagen.demo --weights artifacts/poids_inference/cvae_decodeur.weights.h5 --model cvae
```

Ces opérations ne lancent ni apprentissage ni nouvelle évaluation Test. Les poids doivent être ceux de la campagne, fournis localement et de provenance connue. Des sorties de modèles non entraînés ne constituent pas une validation. Une validation de formats et de graine ne suffit pas à établir une provenance ou une qualité clinique.

Les valeurs historiques ne doivent pas être réajustées après consultation du Test. Pour toute nouvelle expérience autorisée, documenter d'abord une configuration distincte et fixer les choix sur Train/Validation, sans modifier les résultats historiques. Les effectifs par classe du Test ne sont pas renseignés dans ce manifeste : l'audit réel du chargeur n'a pas lu ces tableaux.

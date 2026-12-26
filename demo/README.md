# Démonstration locale

L'application utilise [dermagen/demo.py](../dermagen/demo.py). Ce dossier fournit le point d'entrée demandé dans le cahier des charges, sans dupliquer l'application :

```sh
python demo/app.py --weights artifacts/poids_inference/cvae_decodeur.weights.h5 --model cvae
```

Les poids historiques sont privés, locaux et doivent être vérifiés ([preuve](../docs/demo-validation.md)). Pour cGAN, choisir le fichier `cgan_generateur.weights.h5` et `--model cgan`. Le serveur écoute uniquement sur 127.0.0.1. Le [notebook 09](../notebooks/09_demo.ipynb) teste le callback hors réseau sur des tenseurs factices ; aucun serveur public n'est activé par défaut.

La courte vidéo de démonstration et les exemples produits par les vrais poids ont été remis privément au propriétaire ; ils peuvent être remis au professeur via le canal autorisé, pas publiés sur GitHub sans validation des droits. Aucun fichier médical ni modèle ne doit être redistribué. Les sorties sont exclusivement pédagogiques et ne sont pas un diagnostic.

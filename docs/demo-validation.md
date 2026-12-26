# Validation des poids historiques et de la démonstration locale

**26 décembre 2026 — vérification d'inférence sur CPU, sans nouvel entraînement.** Assistance IA ; ne remplace ni l'évaluation scientifique de la campagne ni les contributions individuelles.

## Provenance

L'archive privée fournie par le propriétaire du projet correspond octet pour octet à l'archive ZIP encodée dans la sortie sauvegardée du notebook expérimental original (SHA-256 vérifié localement). Les deux fichiers d'inférence ont été extraits localement et chargés sans `skip_mismatch` dans l'architecture conditionnelle actuelle. Ce contrôle établit leur correspondance avec l'export conservé, non une preuve indépendante de toutes les étapes de leur entraînement.

Commande reproductible avec des fichiers locaux fournis par le propriétaire :

```sh
python -m dermagen.verify_artifacts --cvae-weights artifacts/poids_inference/cvae_decodeur.weights.h5 --cgan-weights artifacts/poids_inference/cgan_generateur.weights.h5
```

| Contrôle | CVAE | cGAN |
| --- | --- | --- |
| Chargement strict des poids exportés | Réussi | Réussi |
| 4 sorties de classe df, graine 42 | RGB 64 × 64, uint8 | RGB 64 × 64, uint8 |
| Deux appels à la même graine | Identiques sur cet environnement | Identiques sur cet environnement |
| Requête locale Gradio /generate, classes df et vasc | 8 images | 8 images |
| Concordance pixel à pixel entre callback et PNG de l'API | 8/8 | 8/8 |

La galerie Gradio utilise maintenant explicitement PNG, contrairement au WebP avec perte utilisé par défaut dans cette version. Après ce correctif, les seize images livrées par le serveur local sont identiques aux tableaux retournés par le callback. Le serveur était lié à `127.0.0.1`, sans lien public. Aucun tableau Test n'a été chargé, aucun modèle n'a été entraîné pendant ce contrôle.

Une courte vidéo pédagogique et une planche de seize exemples générés par les deux poids vérifiés ont été remises **privément au propriétaire**. Aucun exemplaire d'image ni poids n'est publié ici, les droits et risques de mémorisation des sorties synthétiques restant à examiner conformément à [la fiche licences](licenses.md). Une sortie conditionnée ne constitue ni un diagnostic ni une preuve de validité clinique.

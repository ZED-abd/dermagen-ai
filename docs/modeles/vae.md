# Fiche descriptive du VAE

- **Rôle du modèle et usage pédagogique**. L’autoencodeur variationnel permet d’étudier la reconstruction et l’échantillonnage à partir d’un espace latent probabiliste. Son rôle dans la campagne DermaGen AI reste à vérifier.
- **Source**. L’[inventaire](../sources.md#inventaire-interne-à-léquipe) situe l’implémentation dans `DermaGen-AI.ipynb`. La version et les cellules restent à vérifier.
- **Entrées et sorties**. Le jeu de données cible est DermaMNIST+ en RGB, 64 × 64. Les tenseurs, les paramètres latents et la représentation des sorties de l’implémentation restent à vérifier.
- **Architecture et fonction de perte**. Non vérifiées.
- **Partitions, préparation, configuration et graine**. Non vérifiées pour le VAE.
- **Résultats disponibles**. Non vérifiés.
- **Limites et usages à exclure**. Usage pédagogique uniquement. Les images produites ne doivent pas servir au diagnostic.

- [ ] Faire valider les détails techniques par le responsable du code.

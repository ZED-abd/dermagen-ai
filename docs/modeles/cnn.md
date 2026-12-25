# Fiche descriptive du CNN de référence

- **Rôle du modèle et usage pédagogique**. Classer les images de DermaMNIST+ et servir de référence pour comparer les scénarios d’augmentation et de sur-échantillonnage.
- **Source**. Le [protocole](../../README.md#protocole) décrit la référence CNN. L’[inventaire](../sources.md#inventaire-interne-à-léquipe) situe son implémentation dans `DermaGen-AI.ipynb`. La version et les cellules restent à vérifier.
- **Entrées et sorties**. Le projet cible des images RGB de 64 × 64 pixels. Le format exact des tenseurs, le prétraitement et la représentation de la sortie de classification restent à vérifier.
- **Architecture et fonction de perte**. Non vérifiées.
- **Partitions, préparation, configuration et graine**. Le protocole prévoit les partitions officielles, une validation avant le gel et une évaluation finale sur le Test réel. La configuration exécutée et la graine restent à vérifier.
- **Résultats disponibles**. Non vérifiés.
- **Limites et usages à exclure**. Le protocole précise qu’une seule graine ne permet pas de mesurer la robustesse. Usage pédagogique uniquement. Le CNN ne doit pas servir au diagnostic.

- [ ] Faire valider les détails techniques par le responsable du code.

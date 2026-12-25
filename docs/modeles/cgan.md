# Fiche descriptive du cGAN

- **Rôle du modèle et usage pédagogique**. Le [protocole](../../README.md#protocole) prévoit d’utiliser le réseau antagoniste génératif conditionnel pour augmenter l’entraînement du CNN avec des images synthétiques et pour étudier un scénario TSTR.
- **Source**. L’[inventaire](../sources.md#inventaire-interne-à-léquipe) situe l’implémentation dans `DermaGen-AI.ipynb`. La version et les cellules restent à vérifier.
- **Entrées, sorties et conditionnement**. La génération d’images DermaMNIST+ en RGB, 64 × 64, est conditionnée par la classe dans le protocole. Le bruit d’entrée, la représentation de la classe et le format des sorties restent à vérifier.
- **Architecture et fonction de perte**. Non vérifiées.
- **Partitions, préparation, configuration et graine**. Le protocole réserve l’entraînement du générateur et la préparation des variantes à la partition d’entraînement. La configuration exécutée et la graine restent à vérifier.
- **Résultats disponibles**. Non vérifiés.
- **Limites et usages à exclure**. Le protocole précise qu’une seule graine ne permet pas de mesurer la robustesse. Usage pédagogique uniquement. Les images produites ne doivent pas servir au diagnostic.

- [ ] Faire valider les détails techniques par le responsable du code.

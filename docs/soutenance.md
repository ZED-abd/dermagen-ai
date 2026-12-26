# Soutenance DermaGen AI — 10 minutes

Version de préparation du 26 décembre 2026. Projet académique EMSI ; présentation proposée pour Zakaria, Amine et Ismail. La répartition est à confirmer entre eux. Aucune nouvelle campagne d'entraînement, aucun accès au Test réel, aucune diffusion publique de la démo.

## Déroulé chronométré

| Temps | Intervenant proposé | Contenu à présenter |
| --- | --- | --- |
| 0:00–1:00 | Zakaria | Problème : les classes rares peuvent être mal reconnues malgré une accuracy élevée ; tester l'utilité de données synthétiques. |
| 1:00–2:00 | Amine | Dataset : 10 015 images RGB 64 × 64, 7 classes ; 7 007 Train, 1 003 Validation, 2 005 Test figé. Normalisation /255 ; Train seul pour l'augmentation. |
| 2:00–4:00 | Amine | AE/VAE, CVAE et cGAN ; bruit latent 32, condition one-hot 7 classes. CVAE apprend une distribution avec reconstruction et régularisation KL ; cGAN oppose générateur et discriminateur conditionnés. |
| 4:00–5:00 | Zakaria | Protocole : 7 scénarios, 12 époques CNN et 15 générateurs ; 670 ajouts par méthode, quotas identiques (131 akiec, 279 df, 260 vasc) ; graine 42. |
| 5:00–7:00 | Ismail | Résultats historiques : F1 macro Test réel 23,34 %, oversampling 28,64 %, réel + CVAE 29,08 %, réel + cGAN 16,68 %. Sur Validation, oversampling 28,08 % dépasse CVAE 27,25 %. |
| 7:00–8:00 | Ismail | Interpréter les [matrices de Validation](../results/figures/confusion_reference_validation_original.png) et [courbes CNN](../results/figures/learning_cnn_comparison_from_csv.png) ; le faible écart et la graine unique interdisent de conclure à une supériorité robuste. |
| 8:00–9:30 | Zakaria | Démo locale : variante CVAE puis cGAN, classe df ou vasc, quatre sorties à graine 42. Montrer condition, répétabilité technique et message pédagogique. |
| 9:30–10:00 | Zakaria / Ismail | Limites : déséquilibre, mémorisation non exclue, pas de validité clinique. Perspectives : plusieurs graines, métriques de diversité, validation scientifique indépendante. |

## Préparer la démonstration sur la machine de présentation

1. Dans un environnement Python 3.12 isolé, installer `requirements-demo.txt`.
2. Extraire seulement les poids privés d'inférence autorisés dans `artifacts/poids_inference/` (hors Git).
3. Vérifier les deux poids avec la commande documentée dans [Validation de la démo](demo-validation.md).
4. Démarrer `python -m dermagen.demo --weights artifacts/poids_inference/cvae_decodeur.weights.h5 --model cvae`. Ouvrir l'URL locale annoncée, jamais une URL publique.
5. Générer quatre images de la classe df à graine 42 ; répéter, puis comparer avec cGAN après avoir arrêté le premier serveur et lancé le second avec `--model cgan`.
6. En cas d'indisponibilité de la démo, présenter les agrégats et figures historiques du dépôt. La vidéo et la planche privées ne peuvent être montrées que dans un cadre autorisé ; ne pas les publier.

## Questions probables et réponses attendues

- **Pourquoi le F1 macro ?** Toutes les classes ont le même poids, contrairement à l'accuracy. Le rappel par classe et la Balanced Accuracy complètent l'analyse.
- **Pourquoi Validation et Test séparés ?** Validation permet les choix avant gel ; Test mesure ensuite les scénarios figés. Les résultats historiques de Test ne servent pas à ajuster les modèles.
- **Pourquoi CVAE et cGAN ?** Le premier optimise reconstruction et distribution latente, le second apprend par compétition adverse. Tous deux sont conditionnés par les classes.
- **Le CVAE gagne-t-il ?** Dans cette campagne, il dépasse le CNN réel sur Test, mais son avance de 0,45 point sur le sur-échantillonnage est faible et l'ordre s'inverse en Validation. Une seule graine, donc pas de preuve générale.
- **Que montre la démo ?** Le chargement des vrais poids de confiance et la génération locale reproductible à graine fixe ; pas une qualité médicale ni un diagnostic.
- **Avez-vous éliminé le risque de mémorisation ?** Non. Aucun voisin exact n'a été observé parmi les voisins examinés ; ce contrôle exploratoire ne suffit pas à l'exclure.

## Checklist de répétition (à faire par l'équipe)

- [ ] Attribuer les séquences et vérifier le temps avec un chronomètre.
- [ ] Tester l'écran de présentation et la démo locale hors connexion.
- [ ] Savoir expliquer le protocole, les résultats et les limites sans lire le rapport.
- [ ] Confirmer les droits avant toute utilisation d'images privées et ne jamais publier les fichiers de poids.

Sources : [rapport final](../report/DermaGen_AI_Rapport.pdf), [protocole](../configs/historical_protocol.json), [analyse](../results/README.md), [éthique](ethics.md), [notes de version](release-notes-v1.0.0.md).

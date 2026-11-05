| Approche                | F1 cl. 1 | Temps humain | Temps machine | Cout  | Explicabilite | Export        |
|-------------------------|----------|--------------|---------------|-------|---------------|---------------|
| Manuel (TP 3)           | 0.8669   | ~2 h         | 5 min         | 0 MAD | totale        | MLflow        |
| FLAML 60 s              | 0.855    | 5 min        | 1 min         | 0 MAD | bonne         | MLflow        |
| Orange, Grad. Boosting  | 0.837    | ~45 min      | quelques s    | 0 MAD | bonne         | .pkcls, .ows  |
| KNIME, meilleur modele  | 0.507    | ~2 h         | quelques s    | 0 MAD | moyenne       | .knwf         |
| KNIME, composant AutoML | 0.8426   | ~30 min      | plusieurs min | 0 MAD | moyenne       | .knwf, modele |

Commentaire :
- Le reglage manuel donne le meilleur F1 (0.8669) mais demande le plus de temps humain et d'expertise : a recommander quand le modele est critique et que l'equipe sait regler.
- FLAML atteint 0.855 en 1 minute avec 5 minutes de travail : ideal pour obtenir vite une bonne base et un journal d'essais (reports/flaml.log).
- Orange est tres pedagogique (matrice de confusion, ROC en quelques clics) mais s'arrete au fichier .pkcls : a recommander pour explorer et enseigner, pas pour la production.
- KNIME en nodes manuels a donne de mauvais resultats pour LR et RF avec mes reglages, alors que son composant AutoML atteint environ 0.84 : l'automatisation evite les erreurs de reglage, mais la mise en service reste payante (KNIME Business Hub).
- Aucune approche ne gagne sur tout : l'ecart de 1 a 2 centiemes de F1 entre outils n'est pas significatif (protocoles differents), le choix depend du temps disponible, de l'expertise et du besoin d'export en production.

# TP 6 - Comparaison : manuel, H2O AutoML, FLAML

| Critere              | Manuel (TP 3) | H2O AutoML       | FLAML         |
|----------------------|---------------|------------------|---------------|
| F1 sur le jeu test   | 0.8669        | TON_F1_H2O           | 0.8359      |
| Modele retenu        | foret 300     | Stacked Ensemble | LightGBM      |
| Latence mediane      | non deploye   | 280 a 380 ms     | 11 a 14 ms    |
| Latence p95          | non deploye   | 480 a 590 ms     | 16 a 34 ms    |
| Taille du modele     | 7.8 Mo        | 5.11 Mo      | 0.04 Mo (43 Ko) |
| Dependances en prod  | Python        | Python + Java + serveur H2O | Python |
| Explicabilite        | totale (SHAP, permutation) | faible : il faut remonter dans une dizaine de modeles | bonne : un seul modele LightGBM |

## Commentaire
A F1 proche, FLAML repond environ 25 fois plus vite que H2O (12 ms contre 300 ms), pese quelques Ko et ne depend que de Python. H2O exige Java et un serveur H2O toujours actif : le modele vit dans sa memoire et disparait a un redemarrage. Pour autoriser un paiement en temps reel, je choisirais FLAML. Le reglage manuel a le meilleur F1 et une explicabilite totale, mais il n'a pas ete deploye ici.

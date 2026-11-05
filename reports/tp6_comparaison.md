| Critere              | Manuel (TP 3) | H2O AutoML                  | FLAML           |
|----------------------|---------------|-----------------------------|-----------------|
| F1 sur le jeu test   | 0.8669        | 0.8464                      | 0.8359          |
| Modele retenu        | foret 300     | Stacked Ensemble            | LightGBM        |
| Latence mediane      | (a mesurer)   | 115.9 ms                    | 9.6 ms          |
| Taille du modele     | 7.8 Mo        | 4.7 Mo                      | 44 Ko           |
| Dependances en prod  | Python        | Python + Java + serveur H2O | Python          |
| Explicabilite        | totale        | faible (ensemble de 10 modeles) | bonne       |

## Commentaire
Le reglage manuel a le meilleur F1, mais FLAML est environ 12 fois plus rapide
que H2O (9.6 ms contre 115.9 ms) et n'a aucune dependance serveur. H2O perd son
modele si le serveur redemarre (erreur "Object ... not found" a l'etape 7).
Pour un paiement en temps reel, je retiens FLAML (ou le modele manuel).

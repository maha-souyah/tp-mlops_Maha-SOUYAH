# TP 10 - Bilan

## Mesures (etapes 6 et 7)
| Mesure | req/s | mediane | p95 |
| :--- | :---: | :---: | :---: |
| Modele charge une seule fois | | | |
| Modele recharge a chaque appel | | | |
| 1 processus, 20 clients | | | |
| 2 processus, 20 clients | | | |

## Securite (etapes 9 a 16)
| Pratique | Attaque | Brouillon | Version securisee |
| :--- | :--- | :---: | :---: |
| 1 HTTPS | espion | En clair (HTTP) | Chiffre TLS (HTTPS) |
| 2 Cle d API | dictionnaire | Reussie (admin -> 200) | Bloquee (401) |
| 3 Secrets | docker history | Cle/secret expose | Secret via .env / hors image |
| 4 Validation | entrees piegees | Accepte / 500 | Rejetee (422) |
| 5 Limite de debit | 100 requetes | 100 x HTTP 200 | 60 x 200, 429 (40 x 429) |
| 6 Erreurs discretes | montant = abc | Trace detaillee (21 car. apres debug=False) | Message propre (422 / 500 sans trace) |
| 7 Sans privileges | touch dans models/ | root -> fichier cree | app -> Permission denied |
| 8 Journal | lecture des logs | Cle et donnees en clair | Logs structures (id, version, proba, duree_ms) |

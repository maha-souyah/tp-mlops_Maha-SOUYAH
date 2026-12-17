# TP 11 - Bilan
Parcours mobile : Flutter          Appareil : navigateur (Chrome)

## Contrat (etape 3)
| Champ envoye | Type | Bornes | | Champ renvoye | Type |
|--------------|------|--------|-|---------------|------|
| montant | float | > 0 et <= 1 000 000 | | fraude | bool |
| anciennete | int | 0 a 600 | | probabilite | float |
| freq_24h | int | 0 a 500 | | version_modele | str |
| nuit | int | 0 ou 1 | | id_requete | str |
Codes : 200 succes, 401 cle absente ou invalide, 422 donnees refusees, 429 trop de requetes.

## Flask et Django (etapes 4 a 9)
| Test | Flask v1 | Flask v2 | Django |
|------|----------|----------|--------|
| Mme Benali | Fraude probable, 0.8899 | Fraude probable, 0.8899 | Fraude probable, 0,8899, modele 1.0.0, reference affichee |
| montant = -5 | Transaction normale, 0.0011 (verdict absurde) | Valeur hors bornes : montant | refuse par le formulaire, aucun appel a l'API |
| API arretee | (sans objet) | (sans objet) | Service de prediction indisponible, reessayez plus tard. |

## Plan de tests (etape 17)
| # | Test | Message attendu | Obtenu | Capture |
|---|------|-----------------|--------|---------|
| 1 | Mme Benali | verdict, 0.8899, version, reference | conforme | test1.png |
| 2 | montant = -5 | Donnees saisies invalides. | conforme | test2.png |
| 3 | mauvaise cle | Application non autorisee. | conforme | test3.png |
| 4 | conteneur arrete | Pas de connexion / Service indisponible | conforme | test4.png |
| 5 | API muette | Le service ne repond pas, reessayez. | conforme | test5.png |
| 6 | sans CORS (web) | Pas de connexion au service. | conforme (blocked by CORS policy dans la console) | test6.png |
| 7 | Django, montant -5 | refuse, aucune ligne dans le journal | conforme | test7.png |
| 8 | mode avion (tel.) | Pas de connexion au service. | non teste (pas de telephone) | - |

## Trace (etape 16)
Reference application : REFERENCE_DE_L_APPLI   Reference Django : REFERENCE_DE_DJANGO   Lignes du journal : 2

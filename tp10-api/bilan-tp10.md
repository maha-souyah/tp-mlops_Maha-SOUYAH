# TP 10 - Bilan

## Mesures (etapes 6 et 7)
| Mesure                          | req/s | mediane | p95 |
|---------------------------------|-------|---------|-----|
| Modele charge une seule fois    | 14 | 61.0 ms | 81.9 ms |
| Modele recharge a chaque appel  | 4 | 240.2 ms | 337.4 ms |
| 1 processus, 20 clients         | 15 | 1356.9 ms | 1812.9 ms |
| 2 processus, 20 clients         | 23 | 814.9 ms | 1412.5 ms |

## Securite (etapes 9 a 16)
| Pratique | Attaque | Brouillon | Version securisee |
|----------|---------|-----------|-------------------|
| 1 HTTPS | espion | l'espion lit la cle X-API-Key et le dossier du client en clair | l'espion ne voit que des octets chiffres, la reponse arrive normalement |
| 2 Cle d'API | dictionnaire | cle trouvee en 11 essais (admin) | 14 essais, aucun succes : cle aleatoire de 43 caracteres lue dans l'environnement |
| 3 Secrets | docker history | API_KEY visible dans l'image (history et printenv) | aucune cle dans l'image, fournie au lancement par --env-file |
| 4 Validation | entrees piegees | 200 pour montant negatif, nuit=7 et champ en plus ; 500 pour les autres | 422 pour les six, avant d'appeler le modele |
| 5 Limite de debit | 100 requetes | 100 reponses 200 | 60 reponses 200 puis 40 reponses 429 |
| 6 Erreurs discretes | montant = abc | 500 avec 5420 caracteres de trace (chemin, ligne, bibliotheques) | 422 sobre ; brouillon corrige (debug=False) : Internal Server Error seul |
| 7 Sans privileges | touch dans models/ | whoami = root, fichier pirate cree | whoami = app, Permission denied |
| 8 Journal | lecture des logs | le journal contient la cle et les donnees du client | id, version, probabilite, duree ; les lignes 401, 422, 429 racontent l'attaque |

# TP 7 - Synthese : Prefect, Node-RED, integration continue

| Critere | Prefect | Node-RED | CI (GitHub Actions, GitLab CI) |
|---|---|---|---|
| Ce qui declenche | Planification (cron, lundi 6 h), bouton Run de l'interface, API | Un evenement : clic sur inject, minuterie de 10 s, erreur capturee | Un push ou une pull request sur le depot |
| Qui peut la modifier | Un developpeur Python (flow_mlops.py) | Un profil metier, a la souris, sans code | Un developpeur ou DevOps (fichier YAML du depot) |
| Cas d'echec | Tache Failed, 2 reessais sur le pipeline, execution en rouge, journaux par tache, modele refuse | Noeud catch : incident horodate dans reports/alertes.log et alerte dans Debug | Pipeline rouge, fusion bloquee, notification |
| Versionnement | flow_mlops.py commite dans Git | Export nodered/flows.json commite (a refaire apres chaque changement) | Le fichier YAML est dans le depot |
| Adapte pour | Traitements recurrents ecrits en Python (reentrainement) | Brancher le traitement sur des evenements et surveiller le service, sans code | Valider le CODE a chaque modification (tests, build) |

Conclusion : Prefect execute et surveille des traitements recurrents ; Node-RED les branche sur des evenements sans code ; la CI valide le code a chaque modification. Les trois sont complementaires.

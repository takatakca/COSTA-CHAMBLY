# WORKLOG — COSTA-CHAMBLY

## 2026-11-10 · ChatGPT · Création du registre public

- **Source** : dossier R2NETTE V9 préparé précédemment, 81 pages, accompagné des photographies, vidéos et justificatifs.
- **Vérifications** : présence de texte sélectionnable sur 81/81 pages; 59 photos de site; 17 vidéos distinctes; 2 documents de dépenses; inventaire SHA-256 dans l'index V10 livré au propriétaire.
- **Actions** : création de l'index public, chronologie, rapprochement financier, procédure OCR et archivage; conservation des réserves sur identité, dates et coûts.
- **Non fait à cette étape** : import des originaux et de la transcription complète dans un stockage sécurisé distant; dépôt d'un véritable dossier dans le portail privé BesoinAvocat; confirmation policière; preuve des heures de travail.
- **Prochaine reprise** : compléter les dates, approbations, identités, bordereaux et preuves de paiement, puis enregistrer le lien de l'archive sécurisée.
- Aucun code déployé et aucune publication d'images de tiers.

## 2026-12-05 · Codex pour Taktak · Vérification du registre

- Base examinée `1310dddb2c5d2506d2a05c8e5a3ebd0b18951e40`. Lecture des 11 documents Markdown, de l’inventaire, de l’historique de la PR nº 1 et des notes du dossier dans Drive. Aucun ticket ni aucune PR ouverte au début de la vérification.
- 79 liens Markdown relatifs résolus. Pour chacune des 59 photos numérotées, les octets lus dans Drive donnent la taille et l’identifiant de blob enregistrés dans Git et dans l’inventaire. Les noms et tailles des huit archives vidéo correspondent au registre. Ce dernier contrôle porte sur les conteneurs ZIP.
- README et index corrigés sur la présence de photographies dans le dépôt public. La facture corrigée a été relue dans l’espace documentaire autorisé. Les versions historiques restent identifiables.
- Contrôle reproductible des liens et des fichiers indexés avec `python3 -m unittest discover -s tests -v` (Python 3.9 ou ultérieur).
- Le portail de production présente une page d’accueil publique. La validation du versement exige de retrouver les pièces en ouvrant le dossier depuis le profil client Costa. Aucun reçu de versement vérifié à cette étape.

— Codex pour Taktak


## 2026-12-05 · Taktak · Reprise et audit de l'état documentaire

- Base vérifiée : `main` à `900b5e34452e`. PR #1 et #2 fusionnées; aucune PR ouverte et aucune issue ouverte dans COSTA-CHAMBLY au moment de la reprise.
- PR #2 : contrôles du registre documentaire fusionnés; workflow GitHub Actions « Vérification du registre » terminé avec conclusion `success` le 2026-12-06 00:48 UTC.
- Dépôt relu : README, WORKLOG, INDEX, CHRONOLOGIE, RAPPROCHEMENT_FINANCIER, TRACE_2026-11-18, facture R2NETTE et inventaire médias. Les contrôles antérieurs (79 liens, 59 photos concordantes, huit archives vidéo concordantes) ne sont pas répétés.
- Drive relu : dossier maître COSTA et sous-dossier « Contestation expert »; lettre de contestation et contestation motivée datées du 25 novembre retrouvées; police d'assurance SOP-5352 (147 pages) présente dans le classement.
- État factuel conservé : la contestation couvre plomberie/tuyaux, portes avant et arrière, nettoyage R2NETTE, équipements et pertes de loyers. Le dossier ne contient pas de preuve d'envoi à l'expert/assureur; aucun envoi n'a été effectué par cette reprise.
- Finances : R2NETTE 10 347,75 $ TTC (document désigné facture, mais exécution, destinataire légal, numérotation fiscale et règlement non établis dans les pièces consultées); Recybac 787,58 $ TTC (reçu indiquant paiement); plomberie 1 724,63 $ TTC (solde/paiement non confirmé); portes 9 922,34 $ TTC déclaré dans la contestation, facture détaillée à obtenir. Éviter les doubles comptes entre provision conteneur de 600 $ et reçu Recybac de 685 $ HT.
- Bloqueurs à fermer avant dossier final : (1) preuve de dépôt des pièces au profil client Costa dans BesoinAvocat; (2) confirmation du rapport policier original et numéro officiel; (3) identité légale et qualité du mandant; (4) feuilles d'heures signées et dates réelles J1–J4; (5) facture R2NETTE corrigée du 18 août 2026 et preuve de paiement; (6) pièces détaillées portes et plomberie; (7) bail et justificatifs de perte de loyers; (8) pièces/rapport complet de l'expert et réponse écrite; (9) inventaire des biens et statut de propriété; (10) vérification des droits d'accès et de conservation des preuves.
- Sécurité documentaire : le dépôt GitHub est public et contient des photos; le classement Drive privé contient les originaux et pièces sensibles. Aucune modification de visibilité n'a été faite pendant cette reprise; décision de confidentialité à traiter séparément, sans supprimer ni altérer les originaux.
- Aucune dépense, aucun achat, aucun abonnement, aucun envoi externe, aucune modification Stripe, aucune suppression de pièce, aucune déclaration de cause ou de responsabilité n'a été effectué.
- Prochaine étape : obtenir les confirmations et documents manquants, puis compléter le dossier client privé Costa; préparer toute communication externe en brouillon seulement jusqu'à autorisation explicite de Matt par item.

— Taktak


## 2026-12-06 · Taktak · Finalisation documentaire et comparaison concurrentielle

- Reprise du dépôt et des dossiers Drive : PR #3 CI vérifiée success; PR #1 et #2 déjà fusionnées. Aucune application web à déployer dans ce dépôt.
- Création de la matrice de contestation reliant huit thèmes litigieux aux pièces, lacunes et demandes documentaires : dossier/MATRICE_CONTESTATION_EXPERT.md.
- Analyse d'un seul concurrent direct de la documentation terrain après sinistre, Encircle : dossier/ANALYSE_CONCURRENT_ENCIRCLE.md. Les capacités sont citées à partir des pages officielles; aucun compte, essai, achat ou abonnement créé.
- Les améliorations sans coût immédiates sont le registre de garde, l'index par zone, le journal d'événements et le rapport maître lié aux pièces. Les deux premiers livrables documentaires sont préparés; aucune mesure, heure, date de travaux ou preuve non fournie n'est inventée.
- BesoinAvocat : la fiche Drive et le classement des pièces existent; l'enregistrement dans le profil privé Costa n'est toujours pas prouvé par une capture ou un reçu de portail. La session navigateur connectée n'est pas disponible dans ce contexte. Ne pas prétendre que le dossier est déposé.
- Communications externes : lettre à l'expert repérée, toujours non envoyée selon les pièces lues. Aucun envoi sans approbation explicite de Matt pour cet item.
- Bloqueurs propriétaire / tiers maintenus : rapport policier original et numéro RSL; identité/mandat du client; feuilles d'heures signées et dates J1–J4; preuve de paiement R2NETTE et détails fiscaux; preuve de paiement plomberie; facture détaillée des portes; bail et historique locatif; rapport complet de l'expert; confirmation de dépôt au portail.
- Aucun achat, abonnement, paiement, envoi externe, changement de Stripe, suppression ou altération d'original effectué.

— Taktak


## 2026-12-06 · Taktak · Registre de garde ajouté

- Ajout d'un modèle vierge de chaîne de possession dans dossier/REGISTRE_CHAINE_DE_GARDE.md. Il n'invente aucune opération historique et prévoit SHA-256, dates/fuseaux, opérations, autorisations et preuves de transmission.
- Mise à jour de l'analyse Encircle pour distinguer les fonctions annoncées chez le concurrent des améliorations documentaires réellement livrées ici.
- Le classement spatial et les métadonnées média détaillées restent à compléter après inspection des originaux; aucune attribution de zone, date EXIF ou mesure n'est inventée.

— Taktak


## 2026-12-06 · Taktak · Réconciliation des pièces originales

- Relecture directe des PDFs Drive : facture R2NETTE corrigée du 18 août 2026, reçu Recybac, note portes, rapport V9 et police SOP-5352.
- Facture R2NETTE : référence R2N-COSTA-2026-001 et numéros TPS/TVQ sont imprimés; le paiement et les heures réelles restent non prouvés.
- Recybac : reçu 787,58 $ TTC marqué PAYÉ le 24 août 2026, mais client indiqué « Chambly Pizzeria »; clarifier le lien avec l'assuré/demandeur.
- Portes : 8 130 $ HT + TPS 406,50 $ + TVQ 810,97 $ = 9 347,47 $, différent de 9 922,34 $ communiqué; écart 574,87 $ à justifier.
- Police SOP-5352 : assuré nommé Constantinos Chronis, entreprise individuelle, activité de propriétaire foncier; bâtiment assuré 967 170 $, franchise de base 2 500 $, règle proportionnelle 90 %, franchise spéciale eau 5 000 $, BA4 pertes de loyers 78 280 $.
- PA6 et BA4 contiennent une exclusion pour un emplacement connu comme vacant/inoccupé/fermé plus de 30 jours consécutifs. L'avenant SOP-EBV1 est distinct et concerne le bris des machines. Aucune conclusion de couverture n'est tirée; périodes d'occupation et application des clauses à faire confirmer par l'assureur.
- Le champ de contresignature de la police apparaît dans l'extraction texte; la signature elle-même doit être vérifiée visuellement sur la copie originale ou confirmée par le courtier.
- Note détaillée ajoutée : dossier/REVUE_POLICE_SOP-5352.md. Matrice de contestation mise à jour pour refléter les pièces réelles et les écarts.
- Aucun courriel externe, aucune demande à l'assureur, aucun paiement, achat ou abonnement effectué.

— Taktak


## 2026-12-06 · Taktak · Vérification après fusion

- PR #3 et PR #4 fusionnées; main vérifié à fb067fdbacdfdfe998983b60589c82dadf8db709 après PR #4.
- Workflow « Vérification du registre » de la PR #4 : conclusion success; workflow déclenché sur main après fusion : conclusion success.
- Vérification GitHub : 0 PR ouverte et 0 issue ouverte dans COSTA-CHAMBLY à cette passe.
- Livrables sur main : matrice de contestation, analyse concurrentielle Encircle, modèle vierge de chaîne de possession, revue SOP-5352, WORKLOG mis à jour.
- Livrables Drive vérifiés en lecture après écriture : note de finalisation, registre vierge de chaîne de possession, revue de police et rapprochement financier.
- Reste non exécutable sans geste propriétaire/tiers : dépôt au profil client privé Costa dans BesoinAvocat (session navigateur authentifiée indisponible); original policier et référence officielle; mandat/titre; feuilles d'heures et dates; preuve de paiement R2NETTE; lien du paiement Recybac avec l'assuré; facture détaillée des portes; pièces/plombier; bail et calcul des pertes de loyers; confirmation des signatures de police et de la position écrite de l'assureur.
- Aucune communication externe, aucun paiement, aucun achat, aucun abonnement et aucune modification d'original effectués.

— Taktak


## 2026-12-07 · Taktak · Contrôles arithmétiques, points clos et fichiers de reprise

- Base : `main` à `cbd8305`; CI `registre` verte sur ce commit (6 décembre, 16 h 18 UTC), ce qui confirme le point laissé « en cours » dans la note Drive du 6 décembre.
- Ajout de `tests/test_finances.py` : il recalcule la TPS et la TVQ de chaque ligne des tableaux financiers, vérifie les totaux, la ventilation en neuf postes (9 000 $ HT), le rapprochement sans double compte (22 092,45 $) et l'écart des portes. Un test de mutation confirme qu'un montant faussé fait échouer la CI.
- Portes : 9 922,34 $ TTC correspond exactement à 8 630,00 $ HT, soit 500 $ HT de plus que les 8 130 $ déclarés. Il s'agit d'une déduction arithmétique : la facture détaillée reste requise.
- Point du 18 novembre clos : `1000130174.jpg` est un doublon de `PHOTO-COSTA-009.jpg` (même taille, même MD5). Le fichier n'est pas ajouté.
- Facture R2NETTE corrigée datée du 18 août 2026 : la date réelle d'émission doit être confirmée par Matt avant tout envoi (référence consignée comme préparée le 17 novembre; conteneur commandé le 24 août).
- Fichiers de reprise standard ajoutés dans `docs/` (statut, file des tâches, passation, déploiement, décisions), avec un test de leurs liens. Détails dans `dossier/TRACE_2026-12-07.md`.
- Aucun envoi externe, achat, paiement, changement de visibilité ou modification d'original. Aucun texte existant remplacé.

— Taktak


## 2026-12-08 · Taktak · Revérification et courriel de fin bloqué

- État revérifié après la pause : `main` à `1c8b78a`, CI `registre` verte, aucune PR ni issue ouverte, note Drive du 7 décembre relue et conforme.
- Aucun travail d'agent restant sans pièce ou décision nouvelle (voir `docs/TASK_QUEUE.md`).
- **Blocage :** le courriel « TERMINÉ — COSTA-CHAMBLY » à `takatak@muse.ai` n'est pas parti. Le connecteur Gmail demande une nouvelle connexion (deux essais). Resend est interdit et aucun autre service n'est autorisé. Le texte est prêt dans `docs/COURRIEL_TERMINE_2026-12-08.md`.

— Taktak


## 2026-12-08 · Taktak · Reprise documentaire 14 h 13 HNE

- README, WORKLOG, PROJECT_STATUS, TASK_QUEUE, AGENT_HANDOFF et note Drive du 7 décembre relus; deux brouillons de contestation relus. Inventaire ciblé des dossiers privés et recherche Gmail/Drive effectués. Aucune nouvelle pièce originale prioritaire identifiée dans les résultats examinés; recherche non exhaustive.
- Bordereau de préparation actualisé dans le journal privé; dossier non certifié et non transmissible en l'état. Les réserves antérieures restent ouvertes. Aucun original modifié, aucun envoi à un tiers du dossier. Transmission réservée au propriétaire.

— Taktak


## 2026-12-09 · Taktak · Reprise 09 h 32 HNE

- Journaux GitHub et Drive relus. CI du commit bdd0d957 : workflow 48139665869, completed/success, contrôle clos.
- Recherches ciblées de nouvelles réceptions et de pièces historiques; aucune des six pièces prioritaires originales retrouvée dans les résultats examinés. Fiche V10 et transcription V9 relues pour localiser les références existantes; repères privés consignés dans Drive. Aucune réserve probatoire levée par simple mention documentaire.
- Aucun original modifié, aucun envoi aux intervenants du dossier. Dossier non finalisé; attendre les pièces et décisions du propriétaire. Nouvelle CI du présent addendum à vérifier.

— Taktak


## 2026-12-09 · Taktak · Reprise ciblée 11 h 25 HNE

- CI du commit `e545b1e5f76b334fa109df487cff324d012645a3` : workflow 48325347219, run 16, `completed/success`.
- GitHub WORKLOG, TASK_QUEUE et journal Drive relus avant reprise. Recherche ciblée Drive (libellés « mise en demeure », 20 avril 2026, Chambly, 1336 avenue Bourgogne, 616 rue Saint-Pierre, Constantinos Chronis) et Gmail (fenêtre du 20 avril, puis réceptions depuis le 9 décembre) effectuée.
- Résultat : aucun original de la mise en demeure du 20 avril identifié. Un fichier de correspondances « Expert Dufourd » contient un courriel du 20 avril 2026 de Me Christian Dufourd, relatif à une autre affaire / dossier d'équipements; il n'est pas la mise en demeure Chambly et n'est pas versé au dossier Costa. Ne pas le confondre ni l'importer. Aucun nouveau courriel entrant Costa pertinent identifié depuis la reprise précédente.
- Autres recherches spécifiques : aucune pièce authentifiée nouvelle. 0/6 priorités nouvelles. La mention de page 2 du V9 reste une référence secondaire, pas l'original.
- Aucun envoi aux parties, aucun original modifié. Dossier non finalisé. CI de ce commit seulement vérifiée; aucune nouvelle modification code.

— Taktak


## 2026-12-09 · Taktak · Vérification de fin 17 h 10 HNE

- GitHub et Drive relus : WORKLOG (passes du 8 et du 9 décembre), note Drive du 7 décembre et ses trois addenda.
- CI du commit `8fc8e0d448ae37f2d62decc07b4ffbb7276876f6` : run 48349023854 (nº 17), `completed/success`. Le point « nouvelle CI à vérifier » est clos. 11 tests OK en local; 0 PR et 0 issue ouvertes.
- Gmail depuis le 9 décembre : aucune réception Costa. Drive : aucun nouveau fichier dans le dossier maître depuis le 7 décembre.
- Blocage du courriel de fin (8 décembre) levé : Gmail répond, et des envois sont faits le 8 et le 9 décembre. Mise à jour ajoutée à `docs/COURRIEL_TERMINE_2026-12-08.md`.
- Ajouts datés dans `docs/PROJECT_STATUS.md` et `docs/TASK_QUEUE.md`. Les tâches nº 19 à 22 sont reprises du bordereau Drive du 8 décembre; les noms des personnes restent hors du dépôt public.
- État : 0 pièce prioritaire sur 6 authentifiée. Aucune tâche d'agent exécutable sans pièce ou décision de Matt. Le dossier n'est pas finalisable au sens probatoire. Aucun envoi aux intervenants, aucun original modifié.
- Courriel de fin de cette passe : envoyé après la fusion; l'identifiant Gmail est consigné dans la note Drive du 9 décembre (soir).

— Taktak

# TASK_QUEUE — COSTA-CHAMBLY

_Mise à jour : 7 décembre 2026 — Taktak._ Les tâches sont classées par priorité. « Matt » désigne une décision ou un geste du propriétaire; « tiers » une pièce à obtenir d'une autre personne; « agent » ce qu'un agent peut faire seul.

## P0 — Décisions de Matt (rien ne part sans elles)

| # | Tâche | Responsable | État |
|---|---|---|---|
| 1 | Décider de la visibilité du dépôt public (photos, nom de l'assuré, caractéristiques de la police). Options : rendre le dépôt privé; retirer les éléments sensibles de `main` (l'historique Git les conserve); laisser en l'état | Matt | Ouvert |
| 2 | Confirmer la date réelle d'émission de la facture R2NETTE R2N-COSTA-2026-001 (version corrigée datée du 18 août 2026) avant tout envoi | Matt | Ouvert |
| 3 | Autoriser, item par item, l'envoi de la lettre et de la contestation motivée à l'expert (brouillons du 25 novembre dans Drive), après le point 2 | Matt | Ouvert |
| 4 | Déposer les pièces au profil client Costa dans BesoinAvocat, puis conserver un reçu ou une capture | Matt (portail authentifié) | Ouvert |

## P1 — Pièces à obtenir

| # | Pièce | Ferme quoi | Responsable |
|---|---|---|---|
| 5 | Facture détaillée des portes (fournisseur, numéro, date, lignes, taxes) | Écart de 574,87 $; hypothèse de base à 8 630 $ HT | Matt / fournisseur |
| 6 | Feuilles de temps signées et dates réelles J1–J4 | Heures R2NETTE contestées par l'expert | Matt / R2NETTE |
| 7 | Preuve de paiement de la facture R2NETTE | Statut de la créance | Matt |
| 8 | Rapport policier original et numéro d'événement RSL | Référence officielle | Matt / police |
| 9 | Titre, mandat et identité légale du demandeur | Qualité pour réclamer | Matt |
| 10 | Lien entre le payeur du reçu Recybac et le demandeur; bordereau d'enlèvement | Conteneur et évacuation | Matt / Recybac |
| 11 | Rapport du plombier et preuve de paiement de la facture 1071 | Thèse « mauvaises réparations » | Matt / plombier |
| 12 | Bail, historique des loyers, dates d'occupation et de départ du locataire | Perte de loyers (BA4) et clauses de vacance | Matt |
| 13 | Rapport complet et photos de l'évaluateur | Contestation point par point | Assureur (sur demande autorisée) |
| 14 | Inventaire unitaire des 27 lignes d'équipements : propriétaire, fixe ou mobile, preuve d'achat | Équipements intégrés au bâtiment | Matt |

## P2 — Travail d'agent

| # | Tâche | Condition |
|---|---|---|
| 15 | Indexer chaque pièce reçue (cote, date, source, SHA-256), mettre à jour `RAPPROCHEMENT_FINANCIER.md`, la matrice et les tests | À la réception d'une pièce de P1 |
| 16 | Compléter le registre de chaîne de garde à chaque opération réelle | À chaque copie, export ou transmission |
| 17 | Décoder intégralement les 17 MP4 (contrôle jamais achevé) et consigner le résultat | Poste ayant accès direct aux ZIP Drive (environ 340 Mo) |
| 18 | Préparer le dossier court pour l'assureur (dix pages au plus) en brouillon | Après les points 2, 5 et 6 |

## Fait

- 7 décembre 2026 : test arithmétique `tests/test_finances.py` dans la CI; écart des portes expliqué arithmétiquement (8 630 $ HT); doublon `1000130174.jpg` = `PHOTO-COSTA-009.jpg`; date de la facture corrigée signalée; fichiers de reprise `docs/`.
- 6 décembre 2026 : matrice de contestation, revue de la police, registre de garde (modèle), analyse Encircle.
- 5 décembre 2026 : vérification des 79 liens, des 59 photos et des huit archives vidéo.

— Taktak

## Ajouts du 9 décembre 2026 — Taktak

Repris de l'addendum Drive du 8 décembre (bordereau interne). Les noms des personnes restent dans Drive.

| # | Tâche | Ferme quoi | Responsable |
|---|---|---|---|
| 19 | Bail signé et coordonnées du contact chez Costa | Perte de loyers (BA4), occupation | Costa / Matt |
| 20 | Originaux des mises en demeure des 17 et 20 avril 2026, avec preuves de transmission | Chronologie antérieure au sinistre; seule une mention secondaire existe (transcription V9, p. 2) | Matt |
| 21 | Bon de travail et rapport du plombier (nom dans la transcription V9, p. 70–71) | Complète le nº 11 | Matt / plombier |
| 22 | Retirer de la lettre à l'expert tout lien de partage non autorisé avant validation (la lettre cite un dossier Drive) | Envoi du nº 3 | Agent, sur instruction de Matt |

— Taktak

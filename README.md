# COSTA-CHAMBLY — Dossier documentaire

Dépôt de coordination et de traçabilité des travaux de constitution du dossier **R2NETTE / Costa – Chambly (2026)**.

> État : **provisoire — non certifié**. Les faits allégués (vandalisme, accès non autorisé, vols) sont rapportés dans les déclarations et demeurent à établir par les autorités ou une expertise. Le présent dépôt ne contient pas de jugement, d'attestation d'assurance ou de facture acquittée.

## Accès rapide

- [Index du dossier, références et preuves](dossier/INDEX.md)
- [Chronologie et sources](dossier/CHRONOLOGIE.md)
- [Finances et justificatifs](dossier/RAPPROCHEMENT_FINANCIER.md)
- [Protocole de numérisation / OCR](dossier/OCR_ET_ARCHIVAGE.md)
- [Journal de préparation](WORKLOG.md)
- [Matrice de contestation de l'expert](dossier/MATRICE_CONTESTATION_EXPERT.md) · [Revue de la police d'assurance](dossier/REVUE_POLICE_SOP-5352.md) · [Registre de chaîne de garde](dossier/REGISTRE_CHAINE_DE_GARDE.md)
- Reprise par un agent : [état du projet](docs/PROJECT_STATUS.md), [file des tâches](docs/TASK_QUEUE.md), [passation](docs/AGENT_HANDOFF.md), [décisions](docs/DECISIONS.md), [déploiement](docs/DEPLOYMENT.md)

## Portée et état de la constitution (18 novembre 2026)

- **59 photographies** de site et **17 vidéos distinctes**, plus **deux photographies justificatives** (factures / reçus).
- **81 pages** dans le dossier PDF synthèse R2NETTE V9. Les 81 pages possèdent déjà une couche texte, extraite et indexée page par page.
- **4 journées prévues**, dont 1 au niveau commercial et 3 au sous-sol, avec 4 intervenants prévus. Les horaires, dates de chantier exactes et dépenses restent à justifier.
- Devis **9 000 CAD HT** / **10 347,75 CAD TTC**, **pro forma**, et non preuve d'une créance acquittée.
- Pièces commerciales : reçu d'un conteneur C.R.D. et facture de plomberie d'urgence, à rapprocher **sans double facturation**.
- **Mise à jour du 18 novembre 2026** : factures R2NETTE du 2026-11-17 (`dossier/FACTURE_PRO_FORMA_R2NETTE_COSTA_2026-11-17.md` et `dossier/FACTURE_R2NETTE_COSTA_2026-11-17.md`), inventaire médias du 2026-11-17 (`dossier/INVENTAIRE_MEDIAS_2026-11-17.md`) et trace du 2026-11-18 (`dossier/TRACE_2026-11-18.md`) présents dans le dossier.

## Organisation documentaire

Les rapports et versions de travail portent le préfixe `R2NETTE_Costa_Chambly_`; photos `PHOTO-COSTA-001…059`; vidéos `VIDEO-COSTA-001…017`; justificatifs `DOC-COSTA-001…002`.

Le dépôt GitHub est public et contient des photographies du dossier. Les archives complètes, les transcriptions et les pièces complémentaires sont conservées séparément. Consulter la version à jour des pièces dans l’espace documentaire autorisé. Le registre public ne permet pas de confirmer leur versement dans le profil client.

## Lien avec BesoinAvocat

Le dépôt applicatif `takatakca/BESOINAVOCAT.CA` est distinct : il ne doit pas contenir les données nominatives des dossiers réels ni les preuves originales sur sa branche publique. La création d'un véritable dossier dans le bureau privé de BesoinAvocat requiert un accès authentifié à ce portail. Le présent dépôt sert à préparer le dossier et les pièces à y importer.

Les versions de facturation du 17 novembre sont conservées pour l’historique. Une version corrigée figure dans le dossier documentaire privé. Utiliser cette dernière pour identifier la date et la référence de la facture. Le règlement reste à justifier.

Pour vérifier les liens locaux et les photographies indexées, exécuter `python3 -m unittest discover -s tests` depuis la racine du dépôt.

_Mise à jour du registre le 5 décembre 2026. Codex pour Taktak._

Depuis le 7 décembre 2026, la même commande recalcule aussi la TPS, la TVQ et les totaux du rapprochement financier (`tests/test_finances.py`). La CI « Vérification du registre » l'exécute à chaque PR.

_Mise à jour du 7 décembre 2026 — Taktak._

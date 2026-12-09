# PROJECT_STATUS — COSTA-CHAMBLY

_Dernière vérification : 7 décembre 2026, America/Toronto — Taktak._

## Nature du dépôt

Registre documentaire du dossier de sinistre R2NETTE / Costa – Chambly : notes Markdown, 59 photographies et tests de cohérence. **Aucune application, aucun site, aucune base de données, aucun déploiement.** Le dépôt est **public**. Les originaux (vidéos, PDF, police d'assurance, facture corrigée, correspondance) sont dans le Drive privé.

## État vérifié

| Élément | État | Preuve |
|---|---|---|
| Liens internes et 59 photos indexées | Vert | `tests/test_registre.py`, CI « Vérification du registre » verte sur `main` (`cbd8305`, 6 décembre) |
| Arithmétique du rapprochement (TPS, TVQ, totaux, double compte) | Vert | `tests/test_finances.py` (ajouté le 7 décembre) |
| Photo `1000130174.jpg` signalée comme manquante le 18 novembre | Close : doublon de `PHOTO-COSTA-009.jpg` | Même taille (247 237 o) et même MD5; voir [trace du 7 décembre](../dossier/TRACE_2026-12-07.md) |
| Matrice de contestation, revue de police, registre de garde | Livrés le 6 décembre | `dossier/` |
| Lettre et contestation motivée à l'expert (25 novembre) | Brouillons prêts, **non envoyés** | Drive, sous-dossier « Contestation expert » |
| Dépôt des pièces au profil client Costa (BesoinAvocat) | **Non confirmé** | Aucun reçu ni capture du portail |
| Dossier final remis à l'assureur | **Bloqué** | Pièces propriétaire / tiers manquantes, voir [TASK_QUEUE](TASK_QUEUE.md) |

## Montants documentés (TTC)

| Poste | Montant | Statut |
|---|---:|---|
| R2NETTE, R2N-COSTA-2026-001 | 10 347,75 $ | Facture corrigée datée du 18 août 2026; date réelle d'émission, paiement et heures à confirmer |
| Recybac R-104619-697 | 787,58 $ | Reçu marqué payé; payeur à rapprocher du demandeur |
| Plomberie no 1071 | 1 724,63 $ | Paiement non attesté |
| Portes avant et arrière | 9 922,34 $ | Facture détaillée absente; le total correspond à 8 630,00 $ HT et non aux 8 130,00 $ HT déclarés |

Ces montants ne forment pas automatiquement un total réclamable; la provision de conteneur de 600 $ HT incluse chez R2NETTE ne s'additionne pas au reçu Recybac. Voir [RAPPROCHEMENT_FINANCIER](../dossier/RAPPROCHEMENT_FINANCIER.md).

## Risques ouverts

1. **Dépôt public** : photographies du site, nom de l'assuré et caractéristiques de la police sont visibles publiquement. Décision de visibilité réservée à Matt.
2. **Date de la facture R2NETTE corrigée** : 18 août 2026, alors que la référence est consignée comme préparée le 17 novembre et qu'un poste vise un conteneur commandé le 24 août. À confirmer avant tout envoi, y compris dans la lettre à l'expert, qui cite cette date.
3. **Portes** : écart de 574,87 $ entre le total communiqué et le calcul sur 8 130 $ HT.
4. **Vacance / inoccupation** : exclusions PA6 et BA4 à examiner avec les faits d'occupation (voir revue de police).

## Ce que « terminé » veut dire ici

Le travail documentaire réalisable sans pièce nouvelle est fait et versionné. Le dossier ne sera complet, au sens probatoire et pour un dépôt chez l'assureur, qu'après réception et vérification des pièces de la [file des tâches](TASK_QUEUE.md) et l'accord de Matt pour chaque envoi.

— Taktak

## Vérification du 9 décembre 2026 (soir) — Taktak

| Point | État | Preuve |
|---|---|---|
| CI de `main` | Verte | Commit `8fc8e0d`, run 48349023854 (nº 17), `completed/success` |
| Tests locaux sur `main` | 11 OK | `python3 -m unittest discover -s tests` |
| PR et issues ouvertes | 0 / 0 | API GitHub |
| Nouvelles réceptions Costa dans Gmail depuis le 9 décembre | Aucune | Recherche : Costa, Chambly, 1336, Bourgogne, SOP-5352, R2NETTE, Recybac |
| Nouveaux fichiers dans le dossier Drive maître depuis le 7 décembre | Aucun | Seule la note du 7 décembre a reçu des addenda (8 et 9 décembre) |
| Pièces prioritaires authentifiées | 0 sur 6 | Passes du 8 et du 9 décembre |
| Courriel de fin | Blocage du 8 décembre levé : Gmail répond, envois faits le 8 et le 9 décembre | Boîte d'envoi Gmail |

Aucune tâche d'agent ne reste exécutable sans pièce nouvelle ou décision de Matt.

— Taktak

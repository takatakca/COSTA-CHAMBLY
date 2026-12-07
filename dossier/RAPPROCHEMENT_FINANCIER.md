# Rapprochement financier provisoire — COSTA / Chambly

**Estimation R2NETTE : 9 000,00 $ avant taxes; 10 347,75 $ taxes comprises.** Le montant est prévisionnel. La quantité **128 heures-personnes** (4 employés × 8 h × 4 journées) est le modèle budgétaire et non un relevé d'heures signé.

| Poste/document | Montant avant taxes | Taxes comprises | Traitement |
|---|---:|---:|---|
| R2NETTE V9 — ensemble du service | 9 000,00 $ | 10 347,75 $ | Pro forma; montants et travaux à justifier |
| Provision de conteneur incluse dans l'ensemble | 600,00 $ | — | NE PAS additionner au total du devis |
| Recybac R-104619-697 | 685,00 $ | 787,58 $ | Reçu du conteneur : écart +85,00 $ HT à rapprocher avec la provision |
| Plomberie, facture no 1071 | 1 500,00 $ | 1 724,63 $ | Facture d'une prestation distincte; paiement non confirmé |

Les **deux justificatifs fournisseurs** totalisent 2 185,00 $ avant taxes / 2 512,21 $ taxes comprises. Ne pas les cumuler automatiquement avec le montant de l'estimation R2NETTE.

Rapprochement restant : reçus de déplacement, achats de produits et consommables, frais réels de location ou équipements, factures de conteneur et d'élimination, feuilles de temps et demande d'intervention. Aucune prestation non réalisée ne doit être facturée.

## Contrôles arithmétiques du 7 décembre 2026 — Taktak

Calculs refaits au cent près (TPS 5 %, TVQ 9,975 %, arrondi par taxe) et vérifiés à chaque PR par `tests/test_finances.py`. Ces contrôles portent sur l'arithmétique seulement : ils ne prouvent ni l'exécution des travaux ni un paiement.

| Contrôle | Résultat |
|---|---|
| R2NETTE : neuf postes de la ventilation V9 | Somme 9 000,00 $ HT; TPS 450,00 $; TVQ 897,75 $; 10 347,75 $ TTC — concordant |
| Recybac R-104619-697, 685,00 $ HT | 787,58 $ TTC — concordant |
| Plomberie no 1071, 1 500,00 $ HT | 1 724,63 $ TTC — concordant |
| Provision de conteneur 600,00 $ HT | 689,85 $ TTC; R2NETTE hors provision 9 657,90 $ — concordant |
| Total consolidé de l'annexe du 17 novembre | 22 092,45 $ — concordant |
| Portes, 8 130,00 $ HT déclaré | 9 347,47 $ TTC calculé; écart de 574,87 $ avec le total communiqué de 9 922,34 $ |

**Portes — constat arithmétique (déduit, non établi).** Le total communiqué de 9 922,34 $ correspond exactement à une base taxable de **8 630,00 $ HT** (TPS 431,50 $ + TVQ 860,84 $). L'écart de 574,87 $ équivaut donc à 500,00 $ HT de plus que le montant déclaré de 8 130,00 $, taxes comprises. Cela peut venir d'un poste supplémentaire de 500,00 $ HT ou d'une base mal reportée : seule la facture détaillée du fournisseur des portes permet de trancher. Ne modifier aucun montant du dossier avant de l'avoir.

**Facture R2NETTE — version corrigée.** La version conservée dans l'espace documentaire privé (relue le 7 décembre 2026) porte la référence R2N-COSTA-2026-001 et la date du 18 août 2026, et reprend les mêmes neuf postes et totaux que le V9 (9 000,00 $ HT, 10 347,75 $ TTC). À confirmer avant tout envoi, en plus du paiement et des heures déjà signalés le 6 décembre : la date portée doit être la date réelle d'émission. Le registre consigne la préparation de cette référence le 17 novembre 2026, et le poste « Conteneur et évacuation » vise un conteneur commandé le 24 août et livré le 25 août. Les dates de prestation (J1 à J4) se documentent séparément, par les feuilles de temps.

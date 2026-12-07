# AGENT_HANDOFF — COSTA-CHAMBLY

_Mise à jour : 7 décembre 2026 — Taktak._ Ce fichier permet au prochain agent de reprendre sans relire tout l'historique.

## Lire dans cet ordre

1. [PROJECT_STATUS](PROJECT_STATUS.md), puis [TASK_QUEUE](TASK_QUEUE.md).
2. Les trois dernières entrées de [WORKLOG](../WORKLOG.md).
3. [MATRICE_CONTESTATION_EXPERT](../dossier/MATRICE_CONTESTATION_EXPERT.md) et [RAPPROCHEMENT_FINANCIER](../dossier/RAPPROCHEMENT_FINANCIER.md).
4. Dans Drive, la note la plus récente du sous-dossier « CONTESTATION EXPERT — COSTA — 2026-11-25 — PREUVES ET REPONSE ». Les notes GitHub et Drive font foi; en cas d'écart, la plus récente l'emporte et l'écart est consigné.

## Où sont les choses

| Quoi | Où |
|---|---|
| Registre public | Ce dépôt, branche `main` |
| Dossier Drive maître | Dossier `1mQv057tYIylKi0YtY4dQ4wQHH8W77Mdc` (« 04 — COSTA CHAMBLY — R2NETTE — DOSSIER SINISTRE ») |
| Contestation, facture corrigée, police d'assurance, vidéos classées | Sous-dossier `1aFVoia4XO2TWxphc5VJ2S9k6rLPFO10w` et ses sous-dossiers 01 à 06 |
| Vidéos originales | Huit ZIP `COSTA_VIDEOS_LOT_0x_SUR_08.zip` + guide de reconstitution V10 |

## Vérifier

```sh
python3 -m unittest discover -s tests -v
```

Neuf tests : liens internes, taille et blob Git des 59 photos, TPS / TVQ et totaux de chaque tableau financier. Un montant modifié dans un document sans recalcul fait échouer la CI.

## Règles de travail (ordres de Taktak et de Matt)

- **Aucun envoi externe** (assureur, expert, courtier, police, tiers) sans le oui de Matt pour cet item précis. Les brouillons restent des brouillons.
- **Aucun achat**, abonnement, essai ou paiement.
- **Travailler par-dessus** : ne jamais remplacer ni réécrire le travail existant. Ajouter des addenda datés et signés; corriger une erreur par une nouvelle ligne.
- **Ne rien inventer** : ni date, ni heure, ni montant, ni numéro. Classer chaque fait : visible sur la pièce, déclaré, affirmé par un fournisseur, déduit, non établi.
- **Dépôt public** : n'y ajouter aucun identifiant privé nouveau (numéros fiscaux, numéros de compte, coordonnées personnelles, contenu de la police au-delà de ce qui y figure déjà). Les détails vont dans Drive.
- **Originaux intouchables** : travailler sur des copies; conserver les empreintes.
- LIVE seulement : pas de maquette ni de données fictives. Pas de WordPress. MongoDB interdit; si une base devient nécessaire, PostgreSQL sur Coolify seulement. Courriel par SMTP seulement, jamais Resend.
- Signer chaque entrée « Taktak » et tenir GitHub et Drive à jour, même en cours de travail.

## Pièges connus

- Le total « 22 092,45 $ » de l'annexe du 17 novembre est un calcul de présentation, pas une créance admise.
- `1000130174.jpg` dans Drive est un doublon de `PHOTO-COSTA-009.jpg` : ne pas l'ajouter comme 60e photo.
- La facture R2NETTE existe en deux versions (17 novembre dans ce dépôt, 18 août dans Drive). Ne pas les présenter comme deux factures distinctes.
- La lettre à l'expert cite la date du 18 août : à revoir si Matt corrige la date (TASK_QUEUE nº 2).

— Taktak

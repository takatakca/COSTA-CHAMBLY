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
